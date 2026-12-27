"""Candidate subsidiary-year panel from DGMS Statistics of Mines Vol. I (Coal), 2010-2015.

Pivots the extracted source cells into one row per subsidiary-year. Values are
the printed numbers only: printed dashes and unlisted entities become missing
(with a status column), never zero, and nothing is derived or reconciled.
This is a candidate source view, not a policy-eligible target.

Run: venv/bin/python -m ml.som_panel
"""
from __future__ import annotations

import pandas as pd

from ml.data_integrity import INDIA

SOM_DIR = INDIA / "dgms_statistics_of_mines_vol1_20261028"
CELLS = SOM_DIR / "som_vol1_source_cells_2010_2015.csv"
OUT = SOM_DIR / "som_vol1_subsidiary_year_candidate_2010_2015.csv"

KEEP = {
    "5.7a": ["fatal_accidents", "serious_accidents", "killed_total", "seriously_injured_total"],
    "1.3": ["no_of_mines", "total_employment_incl_contract", "contract_employment",
            "bg_total_incl_others", "oc_total_incl_others", "ag_total"],
    "1.5": ["manshifts_belowground", "manshifts_opencast", "manshifts_aboveground", "manshifts_total"],
    "2.3": ["gassy_deg_I_only", "gassy_deg_II_only", "gassy_deg_III_only", "gassy_deg_I_and_II",
            "gassy_deg_I_and_III", "gassy_deg_II_and_III", "gassy_deg_I_II_III", "gassy_bg_mines_total"],
}
STATUS_COL = {"5.7a": "accidents_status", "1.3": "employment_status", "1.5": "manshifts_status", "2.3": "gassy_status"}


def build_panel(cells: pd.DataFrame) -> pd.DataFrame:
    keys = cells[["reference_year", "entity_name"]].drop_duplicates()
    panel = keys.rename(columns={"reference_year": "year", "entity_name": "subsidiary"})
    for st, fields in KEEP.items():
        c = cells[cells.statement == st]
        listed = c[c.value_representation != "entity_not_listed"]
        wide = listed[listed.field.isin(fields)].pivot_table(
            index=["reference_year", "entity_name"], columns="field", values="value_as_printed", aggfunc="first")
        wide = wide.apply(pd.to_numeric, errors="coerce").reindex(columns=fields).reset_index()
        wide.columns = ["year", "subsidiary"] + fields
        panel = panel.merge(wide, on=["year", "subsidiary"], how="left")
        status = c.groupby(["reference_year", "entity_name"]).value_representation.agg(
            lambda s: "not_listed" if (s == "entity_not_listed").all() else "listed").reset_index()
        status.columns = ["year", "subsidiary", STATUS_COL[st]]
        panel = panel.merge(status, on=["year", "subsidiary"], how="left")
        panel[STATUS_COL[st]] = panel[STATUS_COL[st]].fillna("statement_not_published_ownerwise")
    return panel.sort_values(["year", "subsidiary"]).reset_index(drop=True)


def run() -> pd.DataFrame:
    panel = build_panel(pd.read_csv(CELLS, dtype={"value_as_printed": str}))
    panel.to_csv(OUT, index=False)
    print(f"{len(panel)} subsidiary-years -> {OUT.relative_to(INDIA.parent)}")
    for col in STATUS_COL.values():
        print(f"  {col}: {panel[col].value_counts().to_dict()}")
    return panel


if __name__ == "__main__":
    run()
