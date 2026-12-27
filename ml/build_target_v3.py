"""Build fatal-accident target table v3 under source-policy Amendment A2.

v3 = target v2 + subsidiary-years 2016-2022 admitted from DGMS SANKET (A2), with
one owner-approved supersession (WCL 2016: 5 -> 6). Any other disagreement
between an existing v2 value and SANKET stops the build. NEC is not admitted from
SANKET (absent from its company statements). The same rule yields v3 outcome
views for fatalities, serious accidents and serious injuries.

v1 and v2 files are read, never written. Outputs go to
indian_coal_safety_data/fatal_accident_target_table_v3_20261028/.
Run: venv/bin/python -m ml.build_target_v3
"""
from __future__ import annotations

import json

import pandas as pd

from ml.build_target_v2 import OUT as V2_DIR
from ml.data_integrity import INDIA
from ml.sa_si_eligibility import load_evidence

SANKET_DIR = INDIA / "sanket_2016_2022_extraction_20261028"
OUT = INDIA / "fatal_accident_target_table_v3_20261028"
POLICY = "indian_coal_safety_data/model_readiness_review_20261027/source_selection_policy.md#amendment-a2"
ADMITTED = "eligible_complete_year_dgms_statutory_precedence_A2"
MEASURE_FIELD = {"fatal_accidents": "fatal_accidents", "fatalities": "killed_total",
                 "serious_accidents": "serious_accidents", "serious_injuries": "seriously_injured_total"}
# DGMS edition-years documented as provisional for 2016-2022 (Standard Note heading).
DGMS_PROVISIONAL = {("DGMS Standard Note 2019", y) for y in (2016, 2017, 2018)}
# Owner-approved supersessions of existing values: (year, subsidiary, measure) -> (old, new).
# The 2016 fatalities / serious-injuries entries replace Ministry-of-Coal-only values so each
# measure is a single-publisher (DGMS) series (owner decision 2026-10-28).
APPROVED_SUPERSESSIONS = {
    (2016, "WCL", "fatal_accidents"): (5, 6),
    (2016, "BCCL", "fatalities"): (6, 12), (2016, "CCL", "fatalities"): (4, 6),
    (2016, "SECL", "fatalities"): (9, 11), (2016, "WCL", "fatalities"): (5, 6),
    (2016, "BCCL", "serious_injuries"): (5, 6), (2016, "CCL", "serious_injuries"): (8, 7),
    (2016, "ECL", "serious_injuries"): (44, 20), (2016, "MCL", "serious_injuries"): (7, 4),
    (2016, "NCL", "serious_injuries"): (13, 11), (2016, "SECL", "serious_injuries"): (27, 24),
    (2016, "WCL", "serious_injuries"): (14, 17),
}
STATEMENT_PAGE = {2016: ("3.2", 42), 2017: ("4.2", 88), 2018: ("5.2", 127), 2019: ("6.2", 166),
                  2020: ("7.2", 203), 2021: ("8.2", 240), 2022: ("9.2", 277)}


def sanket_values() -> pd.DataFrame:
    panel = pd.read_csv(SANKET_DIR / "sanket_subsidiary_year_candidate_2016_2022.csv")
    checks = pd.read_csv(SANKET_DIR / "sanket_cross_checks.csv")
    failed = set(zip(checks[checks.result != "pass"].reference_year, checks[checks.result != "pass"].entity_name))
    listed = panel[(panel.company_table_status == "listed") & (panel.subsidiary != "NEC")]
    listed = listed[[(y, s) not in failed for y, s in zip(listed.year, listed.subsidiary)]]
    rows = [{"year": int(r.year), "subsidiary": r.subsidiary, "measure": m, "sanket_value": int(getattr(r, f))}
            for r in listed.itertuples() for m, f in MEASURE_FIELD.items()]
    return pd.DataFrame(rows)


def a2_decisions(evidence: pd.DataFrame, sanket: pd.DataFrame) -> pd.DataFrame:
    usable = evidence[evidence.source_value_numeric.notna()
                      & (evidence.final_decision_status != "confirmed_extraction_error")
                      & ~evidence.source_edition.str.contains("SANKET", na=False)]
    out = []
    for r in sanket.itertuples():
        g = usable[(usable.reporting_year == r.year) & (usable.entity_name == r.subsidiary)
                   & (usable.measure == r.measure)].drop_duplicates("source_edition")
        differ = g[g.source_value_numeric != r.sanket_value]
        blocking = [e for e in differ[differ.publisher == "DGMS"].source_edition if (e, r.year) not in DGMS_PROVISIONAL]
        out.append({"year": r.year, "subsidiary": r.subsidiary, "measure": r.measure, "sanket_value": r.sanket_value,
                    "a2_status": "unresolved_conflict_nonprovisional_dgms" if blocking else ADMITTED,
                    "blocking_editions": " | ".join(blocking),
                    "superseded_editions": " | ".join(f"{e}={v:g}" for e, v in zip(differ.source_edition, differ.source_value_numeric)),
                    "agreeing_editions": " | ".join(g[g.source_value_numeric == r.sanket_value].source_edition)})
    return pd.DataFrame(out)


def _sanket_fields(d, manifest: pd.Series) -> dict:
    stmt, page = STATEMENT_PAGE[d.year]
    return {
        "target_eligibility_status": ADMITTED, "candidate_origin": "dgms_sanket_2016_2022",
        "candidate_source_id": f"DGMS_SANKET_2016_2022_ST{stmt}",
        "candidate_source_vintage": "retrospective DGMS compilation (2024); not marked provisional",
        "source_document_title": "SANKET: Statistical Analysis & Numbers - Key Evaluation of Trends in Coal Mine Accidents 2016-2022",
        "source_edition": "DGMS SANKET 2016-2022 (2024)", "source_table": f"Statement {stmt}",
        "source_page_locator": f"PDF page {page}", "source_status": "not_marked_provisional_in_statement",
        "source_verification_status": "text-layer extraction; 392/392 internal and cross-table checks pass; back-series equals statutory volumes 2013-2015",
        "source_url": manifest.source_url, "source_file_path": manifest.local_path,
        "source_evidence_json": json.dumps([{"source_id": f"DGMS_SANKET_2016_2022_ST{stmt}", "source_organization": "DGMS",
                                             "table": f"Statement {stmt}", "pdf_page": page, "value": int(d.sanket_value),
                                             "sha256": manifest.sha256, "url": manifest.source_url}]),
        "source_lineage_notes": "CIL aggregate controls excluded; no interpolation or zero imputation; v1 and v2 not modified.",
    }


def build(v2: pd.DataFrame, decisions: pd.DataFrame, manifest: pd.Series) -> pd.DataFrame:
    fa = decisions[(decisions.measure == "fatal_accidents") & (decisions.a2_status == ADMITTED)]
    v3 = v2.copy()
    v3["superseded_value"] = pd.NA
    index = {(r.reporting_year, r.entity_name): i for i, r in zip(v3.index, v3.itertuples())}
    new = []
    for _, d in fa.iterrows():
        key = (d.year, d.subsidiary)
        if key in index:
            i = index[key]
            old = int(v3.at[i, "fatal_accidents"])
            if old == d.sanket_value:
                continue
            if APPROVED_SUPERSESSIONS.get((d.year, d.subsidiary, "fatal_accidents")) != (old, d.sanket_value):
                raise ValueError(f"Unapproved conflict: v2 {d.year} {d.subsidiary}={old}, SANKET={d.sanket_value}")
            for k, v in _sanket_fields(d, manifest).items():
                v3.at[i, k] = v
            v3.at[i, "fatal_accidents"] = int(d.sanket_value)
            v3.at[i, "observation_id"] = f"{d.year}_{d.subsidiary}_fatal_accidents_v3"
            v3.at[i, "admitted_by"] = "amendment_A2_supersedes_v1"
            v3.at[i, "superseded_value"] = old
            v3.at[i, "selection_basis"] = (f"Policy Amendment A2 ({POLICY}); owner-approved supersession of {old} "
                                           f"(Superseded: {d.superseded_editions}).")
            continue
        row = {c: None for c in v2.columns}
        row.update({"observation_id": f"{d.year}_{d.subsidiary}_fatal_accidents_v3", "entity_id": f"CIL_SUB_{d.subsidiary}",
                    "entity_name": d.subsidiary, "aggregation_level": "CIL subsidiary", "reporting_year": int(d.year),
                    "reporting_period_start": f"{d.year}-01-01", "reporting_period_end": f"{d.year}-12-31",
                    "year_basis": "calendar_year", "target_measure": "fatal_accidents", "fatal_accidents": int(d.sanket_value),
                    "selection_basis": f"Policy Amendment A2 ({POLICY}). Superseded: {d.superseded_editions or 'none'}. "
                                       f"Agreeing: {d.agreeing_editions or 'none'}.",
                    "admitted_by": "amendment_A2"})
        row.update(_sanket_fields(d, manifest))
        new.append(row)
    missing = {k for k in APPROVED_SUPERSESSIONS if k[2] == "fatal_accidents"} - {(r.reporting_year, r.entity_name, "fatal_accidents")
                                             for r in v3[v3.admitted_by == "amendment_A2_supersedes_v1"].itertuples()}
    if missing:
        raise ValueError(f"Approved supersession not applied: {missing}")
    out = pd.concat([v3, pd.DataFrame(new)], ignore_index=True)
    return out.sort_values(["reporting_year", "entity_name"]).reset_index(drop=True)


def outcome_views(decisions: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """v3 views for the other measures, plus conflicts with already-eligible values.

    Owner-approved supersessions (APPROVED_SUPERSESSIONS) replace the existing value
    and keep it in `superseded_value`. Any other conflict is not resolved: the
    existing value is kept, SANKET's value recorded beside it, pending a decision.
    """
    v2 = pd.read_csv(V2_DIR / "other_outcome_views_v2.csv")
    frames, conflicts = [], []
    for m in ["fatalities", "serious_accidents", "serious_injuries"]:
        v = v2[v2.measure == m].copy()
        d = decisions[(decisions.measure == m) & (decisions.a2_status == ADMITTED)][["year", "subsidiary", "sanket_value"]]
        v = v.merge(d, on=["year", "subsidiary"], how="outer")
        v["measure"] = m
        eligible = v.status.fillna("").str.startswith("eligible")
        clash = eligible & v.sanket_value.notna() & (v.value != v.sanket_value)
        approved = clash & pd.Series([APPROVED_SUPERSESSIONS.get((y, s, m)) == (old, new) for y, s, old, new
                                      in zip(v.year, v.subsidiary, v.value, v.sanket_value)], index=v.index)
        conflicts.append(v[clash & ~approved][["measure", "year", "subsidiary", "value", "sanket_value", "source_editions"]])
        v["sanket_conflict_value"] = v.sanket_value.where(clash & ~approved)
        v["superseded_value"] = v.value.where(approved)
        v.loc[approved, "status"] = ADMITTED + "_supersedes_moc_only"
        up = v.sanket_value.notna() & (~eligible | approved)
        v.loc[up, "value"] = v.loc[up, "sanket_value"]
        v.loc[up & ~approved, "status"] = ADMITTED
        frames.append(v.drop(columns="sanket_value"))
    views = pd.concat(frames, ignore_index=True).sort_values(["measure", "year", "subsidiary"]).reset_index(drop=True)
    applied = {(r.year, r.subsidiary, r.measure) for r in views[views.superseded_value.notna()].itertuples()}
    expected = {k for k in APPROVED_SUPERSESSIONS if k[2] != "fatal_accidents"}
    if applied != expected:
        raise ValueError(f"Approved other-measure supersessions mismatch: missing {expected - applied}, extra {applied - expected}")
    return views, pd.concat(conflicts, ignore_index=True).rename(columns={"value": "eligible_value_kept"})


def run() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    v2 = pd.read_csv(V2_DIR / "fatal_accident_target_table.csv")
    manifest = pd.read_csv(SANKET_DIR / "sanket_source_manifest.csv").iloc[0]
    decisions = a2_decisions(load_evidence(), sanket_values())
    v3 = build(v2, decisions, manifest)
    views, conflicts = outcome_views(decisions)
    decisions.to_csv(OUT / "amendment_a2_decisions.csv", index=False)
    conflicts.to_csv(OUT / "other_measure_conflicts_pending_decision.csv", index=False)
    v3.to_csv(OUT / "fatal_accident_target_table.csv", index=False)
    views.to_csv(OUT / "other_outcome_views_v3.csv", index=False)
    cov = v3.groupby("reporting_year").size().rename("v3").to_frame().join(
        v2.groupby("reporting_year").size().rename("v2")).fillna(0).astype(int)
    cov.to_csv(OUT / "coverage_by_year_v2_v3.csv")
    print(f"v2 {len(v2)} rows -> v3 {len(v3)} rows; admitted_by: {v3.admitted_by.value_counts().to_dict()}")
    print("A2 decisions:", decisions.groupby(["measure", "a2_status"]).size().to_dict())
    print(cov[cov.v2 != cov.v3].T.to_string())
    print("Other measures, eligible v3:", views[views.status.str.startswith("eligible")].groupby("measure").size().to_dict())
    print("Other-measure conflicts kept pending owner decision:", conflicts.groupby("measure").size().to_dict())


if __name__ == "__main__":
    run()
