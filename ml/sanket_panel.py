"""SANKET 2016-2022 candidate panel and its comparison with existing evidence.

Reads the cells extracted by
indian_coal_safety_data/sanket_2016_2022_extraction_20261028/extract_sanket.py and
writes, in the same folder:
  sanket_subsidiary_year_candidate_2016_2022.csv  one row per subsidiary-year (printed values)
  sanket_vs_som_national_2013_2015.csv             SANKET back-series vs statutory volumes
  sanket_vs_ledger_2016_2022.csv                   SANKET vs every ledger edition, per key

A candidate source view only: nothing here changes the target tables or the policy.
Run: venv/bin/python -m ml.sanket_panel
"""
from __future__ import annotations

import pandas as pd

from ml.data_integrity import INDIA
from ml.sa_si_eligibility import load_evidence

DIR = INDIA / "sanket_2016_2022_extraction_20261028"
MEASURE_FIELD = {"fatal_accidents": "fatal_accidents", "fatalities": "killed_total",
                 "serious_accidents": "serious_accidents", "serious_injuries": "seriously_injured_total"}


def candidate_panel(cells: pd.DataFrame) -> pd.DataFrame:
    x2 = cells[cells.statement.str.endswith(".2")]
    listed = x2[x2.value_representation == "numeric_value"]
    wide = listed.pivot_table(index=["reference_year", "entity_name"], columns="field",
                              values="value_as_printed", aggfunc="first").reset_index()
    keys = x2[["reference_year", "entity_name"]].drop_duplicates()
    panel = keys.merge(wide, how="left")
    panel = panel.rename(columns={"reference_year": "year", "entity_name": "subsidiary"})
    panel["company_table_status"] = panel.fatal_accidents.notna().map({True: "listed", False: "not_listed"})
    cause = cells[cells.statement.str.match(r"^\d\.[56]$")].pivot_table(
        index=["reference_year", "entity_name"], columns="field", values="value_as_printed", aggfunc="first").reset_index()
    cause.columns = ["year", "subsidiary", "cause_table_fatal_accidents", "cause_table_serious_accidents"]
    cols = ["year", "subsidiary", "company_table_status"] + list(MEASURE_FIELD.values())
    return panel[cols].merge(cause, how="left").sort_values(["year", "subsidiary"]).reset_index(drop=True)


def national_check() -> pd.DataFrame:
    sk = pd.read_csv(DIR / "sanket_national_2013_2022.csv").rename(columns={
        "fatalities": "killed_total", "seriously_injured": "seriously_injured_total"})
    som = pd.read_csv(DIR / "som_vol1_all_india_2013_2015.csv")
    m = som.merge(sk, on="reference_year", suffixes=("_som", "_sanket"))
    for f in ["fatal_accidents", "killed_total", "serious_accidents", "seriously_injured_total"]:
        m[f"{f}_match"] = m[f"{f}_som"] == m[f"{f}_sanket"]
    return m


def ledger_comparison(panel: pd.DataFrame) -> pd.DataFrame:
    ev = load_evidence()
    ev = ev[ev.source_value_numeric.notna() & ev.reporting_year.between(2016, 2022)
            & (ev.final_decision_status != "confirmed_extraction_error")]
    rows = []
    for r in panel[panel.company_table_status == "listed"].itertuples():
        for m, field in MEASURE_FIELD.items():
            v = getattr(r, field)
            g = ev[(ev.reporting_year == r.year) & (ev.entity_name == r.subsidiary) & (ev.measure == m)]
            g = g.drop_duplicates("source_edition")
            prior = g[g.source_edition.str.contains("SANKET", na=False)]
            others = g[~g.source_edition.str.contains("SANKET", na=False)]
            rows.append({
                "year": r.year, "subsidiary": r.subsidiary, "measure": m, "sanket_value": int(v),
                "earlier_sanket_transcription": prior.source_value_numeric.iloc[0] if len(prior) else None,
                "other_dgms": " | ".join(f"{e}={x:g}" for e, x, p in zip(others.source_edition, others.source_value_numeric, others.publisher) if p == "DGMS"),
                "moc": " | ".join(f"{e}={x:g} ({s})" for e, x, p, s in zip(others.source_edition, others.source_value_numeric, others.publisher, others.source_period_status) if p != "DGMS"),
                "moc_minus_sanket_complete_year": "; ".join(f"{x - v:+g}" for x, p, s in zip(others.source_value_numeric, others.publisher, others.source_period_status)
                                                             if p != "DGMS" and s == "complete_year_as_reported"),
                "ledger_status": ",".join(sorted(set(g.final_decision_status))) or "no_ledger_evidence",
            })
    return pd.DataFrame(rows)


def run() -> None:
    cells = pd.read_csv(DIR / "sanket_source_cells_2016_2022.csv", dtype={"statement": str})
    panel = candidate_panel(cells)
    nat = national_check()
    comp = ledger_comparison(panel)
    panel.to_csv(DIR / "sanket_subsidiary_year_candidate_2016_2022.csv", index=False)
    nat.to_csv(DIR / "sanket_vs_som_national_2013_2015.csv", index=False)
    comp.to_csv(DIR / "sanket_vs_ledger_2016_2022.csv", index=False)

    print(f"Panel: {len(panel)} subsidiary-years; listed {int((panel.company_table_status == 'listed').sum())}")
    print("National 2013-2015 all cells match statutory volumes:", bool(nat.filter(like="_match").all().all()))
    t = comp.dropna(subset=["earlier_sanket_transcription"])
    print(f"Earlier audit's SANKET transcription agrees: {int((t.earlier_sanket_transcription == t.sanket_value).sum())}/{len(t)}")
    diffs = [float(d) for s in comp.moc_minus_sanket_complete_year for d in s.split("; ") if d]
    print(f"MoC complete-year minus SANKET: higher {sum(d > 0 for d in diffs)}, equal {sum(d == 0 for d in diffs)}, lower {sum(d < 0 for d in diffs)}")
    print("Ledger status of SANKET keys:", comp.ledger_status.value_counts().to_dict())


if __name__ == "__main__":
    run()
