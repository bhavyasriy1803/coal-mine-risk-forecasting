"""Serious-accident / serious-injury eligibility view and source-conflict register.

Applies the same source-selection policy and the same documented overrides
used for fatal_accident_target_table_v1 to the serious_accidents and
serious_injuries evidence already in the row-level decision ledger. Nothing
is re-extracted, repaired or reconciled here; source values are copied as-is.

Writes only to indian_coal_safety_data/sa_si_verification_20261028/.
Run: venv/bin/python -m ml.sa_si_eligibility
"""
from __future__ import annotations

import re

import numpy as np
import pandas as pd
from scipy.stats import binomtest

from ml.data_integrity import ROOT, INDIA

LEDGER = INDIA / "indian_only_data_inventory_v1_20261027/data/target_views/row_level_source_decision_evidence_1999_2025.csv"
FA_TARGET = INDIA / "fatal_accident_target_table_v1_20261027/fatal_accident_target_table.csv"
OUT = INDIA / "sa_si_verification_20261028"
MEASURES = ["fatal_accidents", "fatalities", "serious_accidents", "serious_injuries"]
ELIGIBLE = "eligible_verified_complete_year"

# Overrides documented in fatal_accident_target_table_v1_20261027/target_table_build_report.md,
# applied identically to every measure.
EXCLUDE_YEARS = {2023: "subject to DGMS reconciliation; no reconciliation documented (FA v1 rule)"}
PROVISIONAL_YEARS = {2011: "values explicitly provisional (FA v1 rule)",
                     2012: "values explicitly provisional (FA v1 rule)"}


def _edition_year(edition: str) -> float:
    """Approximate publication year; SANKET 2016-2022 was published after 2022."""
    if "SANKET" in str(edition) and "2016-2022" in str(edition):
        return 2023
    years = [int(y) for y in re.findall(r"(\d{4})", str(edition))]
    return float(max(years)) if years else np.nan


def _publisher(row: pd.Series) -> str:
    text = f"{row.source_organization} {row.source_edition}"
    if "DGMS" in text or "Directorate General of Mines Safety" in text:
        return "DGMS"
    if "Ministry of Coal" in text or "MoC" in text or "Safety in Coal Mines" in text:
        return "Ministry of Coal"
    return "unknown"


def load_evidence() -> pd.DataFrame:
    df = pd.read_csv(LEDGER)
    df = df[(df.aggregation_level == "subsidiary") & df.measure.isin(MEASURES)].copy()
    df["edition_year"] = df.source_edition.map(_edition_year)
    df["publisher"] = df.apply(_publisher, axis=1)
    return df


def eligibility_view(evidence: pd.DataFrame, measure: str) -> pd.DataFrame:
    """One row per subsidiary-year with an eligible value for `measure`, else absent."""
    d = evidence[evidence.measure == measure]
    keys = d.groupby(["reporting_year", "entity_name"])
    rows = []
    for (year, ent), g in keys:
        status = "eligible"
        if not (g.final_decision_status == ELIGIBLE).all():
            status = "excluded: " + "; ".join(sorted(set(g.final_decision_status) - {ELIGIBLE}))
        elif year in EXCLUDE_YEARS:
            status = "excluded: " + EXCLUDE_YEARS[year]
        elif year in PROVISIONAL_YEARS:
            status = "excluded: " + PROVISIONAL_YEARS[year]
        values = g.source_value_numeric.dropna().unique()
        rows.append({"reporting_year": int(year), "subsidiary": ent, "measure": measure,
                     "value": float(values[0]) if status == "eligible" and len(values) == 1 else np.nan,
                     "status": status, "n_source_editions": g.source_edition.nunique(),
                     "source_editions": " | ".join(sorted(g.source_edition.astype(str).unique()))})
    return pd.DataFrame(rows)


def conflict_register(evidence: pd.DataFrame) -> pd.DataFrame:
    """Every subsidiary-year-measure where usable source editions print different numbers."""
    usable = evidence[evidence.source_value_numeric.notna()
                      & ~evidence.final_decision_status.isin(["confirmed_extraction_error", "partial_year_exclusion"])]
    rows = []
    for (year, ent, m), g in usable.groupby(["reporting_year", "entity_name", "measure"]):
        g = g.drop_duplicates("source_edition").sort_values("edition_year")
        if g.source_value_numeric.nunique() < 2:
            continue
        first, last = g.iloc[0], g.iloc[-1]
        rows.append({"reporting_year": int(year), "subsidiary": ent, "measure": m,
                     "values_by_edition": " | ".join(f"{e}: {v:g}" for e, v in zip(g.source_edition, g.source_value_numeric)),
                     "earliest_edition": first.source_edition, "earliest_value": first.source_value_numeric,
                     "latest_edition": last.source_edition, "latest_value": last.source_value_numeric,
                     "latest_minus_earliest": last.source_value_numeric - first.source_value_numeric,
                     "cross_organisation": first.publisher != last.publisher})
    return pd.DataFrame(rows)


def revision_direction(register: pd.DataFrame) -> pd.DataFrame:
    out = []
    for m in MEASURES:
        d = register[register.measure == m].latest_minus_earliest
        up, down = int((d > 0).sum()), int((d < 0).sum())
        out.append({"measure": m, "conflicting_keys": len(d), "later_higher": up, "later_lower": down,
                    "mean_change": round(d.mean(), 2) if len(d) else np.nan,
                    "sign_test_p": round(binomtest(up, up + down).pvalue, 4) if up + down else np.nan})
    return pd.DataFrame(out)


def predictor_coverage(views: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """How many eligible FA targets have an eligible prior-year SA and SI value."""
    fa = pd.read_csv(FA_TARGET)[["reporting_year", "entity_name", "fatal_accidents"]]
    fa.columns = ["year", "subsidiary", "fatal_accidents"]
    s = fa.copy()
    for m in ["fatal_accidents", "serious_accidents", "serious_injuries"]:
        v = fa if m == "fatal_accidents" else views[m][views[m].status == "eligible"].rename(
            columns={"reporting_year": "year", "value": m})[["year", "subsidiary", m]]
        s = s.merge(v.assign(year=v.year + 1).rename(columns={m: f"lag1_{m}"})[["year", "subsidiary", f"lag1_{m}"]],
                    on=["year", "subsidiary"], how="left")
    s["has_lag_fa"] = s.lag1_fatal_accidents.notna()
    s["has_lag_fa_sa_si"] = s[["lag1_fatal_accidents", "lag1_serious_accidents", "lag1_serious_injuries"]].notna().all(axis=1)
    return s


def run() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    ev = load_evidence()
    views = {m: eligibility_view(ev, m) for m in MEASURES}
    for m in ["serious_accidents", "serious_injuries"]:
        views[m].to_csv(OUT / f"{m}_eligibility_view.csv", index=False)
    reg = conflict_register(ev)
    reg.to_csv(OUT / "source_conflict_register_all_measures.csv", index=False)
    direction = revision_direction(reg)
    direction.to_csv(OUT / "revision_direction_by_measure.csv", index=False)
    cov = predictor_coverage(views)
    cov.to_csv(OUT / "fa_targets_with_eligible_lag_predictors.csv", index=False)

    fa_check = views["fatal_accidents"]
    print("FA view under these rules (2013 two-edition admission not applied):",
          int((fa_check.status == "eligible").sum()), "eligible; published v1 table has 110")
    for m in ["serious_accidents", "serious_injuries"]:
        v = views[m]
        print(f"\n{m}: {int((v.status == 'eligible').sum())} eligible of {len(v)} subsidiary-years")
        print("  eligible by year:", v[v.status == "eligible"].groupby("reporting_year").size().to_dict())
    print("\nRevision direction (latest minus earliest edition):\n", direction.to_string(index=False))
    print(f"\nEligible FA targets: {len(cov)}; with eligible lag FA: {int(cov.has_lag_fa.sum())}; "
          f"with eligible lag FA+SA+SI: {int(cov.has_lag_fa_sa_si.sum())}")
    print("  FA+SA+SI samples by year:", cov[cov.has_lag_fa_sa_si].groupby("year").size().to_dict())


if __name__ == "__main__":
    run()
