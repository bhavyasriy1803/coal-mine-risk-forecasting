"""Build fatal-accident target table v2 under source-policy Amendment A1.

v2 = every v1 row unchanged + subsidiary-years admitted by A1 (DGMS Statistics of
Mines Vol. I is the controlling value over provisional DGMS editions and
Ministry of Coal tables). The same rule also yields v2 outcome views for
fatalities, serious accidents and serious injuries, kept as separate measures.

v1 files are read, never written. Outputs go to
indian_coal_safety_data/fatal_accident_target_table_v2_20261028/.
Run: venv/bin/python -m ml.build_target_v2
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from ml.data_integrity import INDIA
from ml.sa_si_eligibility import eligibility_view, load_evidence
from ml.som_panel import SOM_DIR

V1 = INDIA / "fatal_accident_target_table_v1_20261027/fatal_accident_target_table.csv"
OUT = INDIA / "fatal_accident_target_table_v2_20261028"
POLICY = "indian_coal_safety_data/model_readiness_review_20261027/source_selection_policy.md#amendment-a1"
SUBS = ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL"]
MEASURE_FIELD = {"fatal_accidents": "fatal_accidents", "fatalities": "killed_total",
                 "serious_accidents": "serious_accidents", "serious_injuries": "seriously_injured_total"}
ADMITTED = "eligible_complete_year_dgms_statutory_precedence"

# DGMS edition-years documented as provisional (the ledger's normalised status is not
# reliable: it labels SOM 2015 and DGMS AR 2014 provisional although neither prints it).
# Evidence: DGMS AR 2012 table notes ("2011 and 2012 explicitly provisional");
# DGMS Standard Notes are provisional by their own heading.
DGMS_PROVISIONAL = {("DGMS Annual Report 2012", 2011), ("DGMS Annual Report 2012", 2012),
                    ("DGMS Standard Note 2016", 2014), ("DGMS Standard Note 2016", 2015)}


def som_values() -> pd.DataFrame:
    cells = pd.read_csv(SOM_DIR / "som_vol1_source_cells_2010_2015.csv", dtype={"value_as_printed": str})
    checks = pd.read_csv(SOM_DIR / "som_vol1_arithmetic_checks.csv")
    manifest = pd.read_csv(SOM_DIR / "som_vol1_source_manifest.csv").set_index("reference_year")
    a = cells[(cells.statement == "5.7a") & (cells.value_representation == "numeric_value")]
    a = a[a.field.isin(MEASURE_FIELD.values())]
    bad = checks[(checks.statement == "5.7a") & (checks.result != "pass")]
    a = a.merge(bad[["reference_year", "entity_name"]].assign(check_failed=True), how="left",
                on=["reference_year", "entity_name"])
    a = a[a.check_failed.isna()]
    inv = {v: k for k, v in MEASURE_FIELD.items()}
    return pd.DataFrame({
        "year": a.reference_year, "subsidiary": a.entity_name, "measure": a.field.map(inv),
        "som_value": a.value_as_printed.astype(int), "pdf_page": a.pdf_page,
        "source_file_path": a.local_source_file,
        "source_url": a.reference_year.map(manifest.source_url),
        "sha256": a.reference_year.map(manifest.sha256)}).reset_index(drop=True)


def a1_decisions(evidence: pd.DataFrame, som: pd.DataFrame) -> pd.DataFrame:
    """Apply Amendment A1 to every SOM key; record what each superseded edition said."""
    rows = []
    usable = evidence[evidence.source_value_numeric.notna()
                      & (evidence.final_decision_status != "confirmed_extraction_error")
                      & ~evidence.source_edition.str.contains("Statistics of Mines", na=False)]
    for r in som.itertuples():
        g = usable[(usable.reporting_year == r.year) & (usable.entity_name == r.subsidiary)
                   & (usable.measure == r.measure)].drop_duplicates("source_edition")
        differ = g[g.source_value_numeric != r.som_value]
        blocking = [e for e in differ[differ.publisher == "DGMS"].source_edition
                    if (e, r.year) not in DGMS_PROVISIONAL]
        rows.append({**r._asdict(),
                     "a1_status": "unresolved_conflict_nonprovisional_dgms" if blocking else ADMITTED,
                     "blocking_editions": " | ".join(blocking),
                     "superseded_editions": " | ".join(f"{e}={v:g}" for e, v in zip(differ.source_edition, differ.source_value_numeric)),
                     "agreeing_editions": " | ".join(g[g.source_value_numeric == r.som_value].source_edition)})
    return pd.DataFrame(rows).drop(columns="Index")


def _new_row(d: pd.Series, columns: list[str]) -> dict:
    evidence = [{"source_id": f"DGMS_SOM_VOL1_{d.year}_ST5.7a", "source_organization": "DGMS",
                 "source_document": f"Statistics of Mines in India, Volume I (Coal), {d.year}",
                 "table": "Statement 5.7a", "pdf_page": int(d.pdf_page), "value": int(d.som_value),
                 "sha256": d.sha256, "url": d.source_url}]
    row = {
        "observation_id": f"{d.year}_{d.subsidiary}_fatal_accidents_v2", "entity_id": f"CIL_SUB_{d.subsidiary}",
        "entity_name": d.subsidiary, "aggregation_level": "CIL subsidiary", "reporting_year": int(d.year),
        "reporting_period_start": f"{d.year}-01-01", "reporting_period_end": f"{d.year}-12-31",
        "year_basis": "calendar_year", "target_measure": "fatal_accidents", "fatal_accidents": int(d.som_value),
        "target_eligibility_status": ADMITTED, "candidate_origin": "dgms_statistics_of_mines_vol1",
        "candidate_source_id": f"DGMS_SOM_VOL1_{d.year}_ST5.7a",
        "candidate_source_vintage": "statutory annual compilation; not marked provisional",
        "source_document_title": f"Statistics of Mines in India, Volume I (Coal), {d.year}",
        "source_edition": f"DGMS Statistics of Mines in India, Volume I (Coal), {d.year}",
        "source_table": "Statement 5.7a", "source_page_locator": f"PDF page {int(d.pdf_page)}",
        "source_status": "not_marked_provisional_in_statement",
        "source_verification_status": "text-layer extraction; statement internal totals pass; cross-checked against ledger editions",
        "source_url": d.source_url, "source_file_path": d.source_file_path,
        "source_evidence_json": json.dumps(evidence),
        "selection_basis": f"Policy Amendment A1 ({POLICY}). Superseded: {d.superseded_editions or 'none'}. "
                           f"Agreeing: {d.agreeing_editions or 'none'}.",
        "source_lineage_notes": "CIL aggregate controls excluded; no interpolation or zero imputation; v1 not modified.",
    }
    return {c: row.get(c) for c in columns}


def build(v1: pd.DataFrame, decisions: pd.DataFrame) -> pd.DataFrame:
    fa = decisions[decisions.measure == "fatal_accidents"]
    keys_v1 = set(zip(v1.reporting_year, v1.entity_name))
    for r in fa.itertuples():  # A1 must never contradict a v1 value
        if (r.year, r.subsidiary) in keys_v1:
            v = v1[(v1.reporting_year == r.year) & (v1.entity_name == r.subsidiary)].fatal_accidents.iloc[0]
            if v != r.som_value:
                raise ValueError(f"v1 {r.year} {r.subsidiary}={v} contradicts SOM {r.som_value}")
    new = [_new_row(d, list(v1.columns)) for _, d in fa[fa.a1_status == ADMITTED].iterrows()
           if (d.year, d.subsidiary) not in keys_v1]
    v2 = pd.concat([v1.assign(admitted_by="v1_rules"),
                    pd.DataFrame(new).assign(admitted_by="amendment_A1")], ignore_index=True)
    return v2.sort_values(["reporting_year", "entity_name"]).reset_index(drop=True)


def outcome_views(evidence: pd.DataFrame, decisions: pd.DataFrame) -> pd.DataFrame:
    """v2 eligibility for the three non-target measures: ledger rules, then A1."""
    frames = []
    for m in ["fatalities", "serious_accidents", "serious_injuries"]:
        v = eligibility_view(evidence, m).rename(columns={"reporting_year": "year"})
        d = decisions[(decisions.measure == m) & (decisions.a1_status == ADMITTED)]
        v = v.merge(d[["year", "subsidiary", "som_value"]], on=["year", "subsidiary"], how="left")
        if ((v.status == "eligible") & v.som_value.notna() & (v.value != v.som_value)).any():
            raise ValueError(f"{m}: A1 contradicts a ledger-eligible value")
        upgrade = v.som_value.notna() & (v.status != "eligible")
        v.loc[upgrade, "value"] = v.loc[upgrade, "som_value"]
        v.loc[upgrade, "status"] = ADMITTED
        frames.append(v.drop(columns="som_value"))
    return pd.concat(frames, ignore_index=True)


def run() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    v1 = pd.read_csv(V1)
    evidence = load_evidence()
    decisions = a1_decisions(evidence, som_values())
    v2 = build(v1, decisions)
    views = outcome_views(evidence, decisions)
    decisions.to_csv(OUT / "amendment_a1_decisions.csv", index=False)
    v2.to_csv(OUT / "fatal_accident_target_table.csv", index=False)
    views.to_csv(OUT / "other_outcome_views_v2.csv", index=False)
    cov = v2.groupby("reporting_year").size().rename("v2").to_frame().join(
        v1.groupby("reporting_year").size().rename("v1")).fillna(0).astype(int)
    cov.to_csv(OUT / "coverage_by_year_v1_v2.csv")
    print(f"v1 {len(v1)} rows -> v2 {len(v2)} rows (+{(v2.admitted_by == 'amendment_A1').sum()} via A1)")
    print("A1 decisions:", decisions.groupby(["measure", "a1_status"]).size().to_dict())
    print(cov[cov.v1 != cov.v2].T.to_string())
    print("Other measures, eligible v2:",
          views[views.status.str.startswith("eligible")].groupby("measure").size().to_dict())


if __name__ == "__main__":
    run()
