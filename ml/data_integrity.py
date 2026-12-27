"""Integrity checks for Indian subsidiary-year safety panels.

Read-only: these checks never repair values. They report rows that are
logically impossible, outcomes outside the source-selection policy, and rows
whose measures were spliced from source editions that disagree.

Run: venv/bin/python -m ml.data_integrity [panel.csv]
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INDIA = ROOT / "indian_coal_safety_data"
ELIGIBLE_PATH = INDIA / "fatal_accident_target_table_v1_20261027/fatal_accident_target_table.csv"
EXPANDED_PATH = INDIA / "expanded_collection/expanded_indian_safety_data.csv"
ENHANCED_PANEL_PATH = INDIA / "enhanced_model_output/enhanced_panel.csv"
ELIGIBLE_STATUS = "eligible_complete_year_nonconflicting"


def logical_violations(panel: pd.DataFrame) -> pd.DataFrame:
    """Rows whose measures contradict each other.

    A fatal accident kills at least one person, so fatalities >= fatal
    accidents; each serious accident injures at least one person, so serious
    injuries >= serious accidents. Missing values are not tested.
    """
    rules = [
        ("fatalities_below_fatal_accidents", "fatalities", "fatal_accidents"),
        ("serious_injuries_below_serious_accidents", "serious_injuries", "serious_accidents"),
    ]
    found = []
    for rule, larger, smaller in rules:
        if not {larger, smaller} <= set(panel.columns):
            continue
        both = panel[larger].notna() & panel[smaller].notna()
        bad = panel[both & (panel[larger] < panel[smaller])]
        for _, r in bad.iterrows():
            found.append({"year": int(r["year"]), "subsidiary": r["subsidiary"], "rule": rule,
                          "detail": f"{larger}={r[larger]:g} < {smaller}={r[smaller]:g}"})
    if {"fatal_accidents", "fatalities"} <= set(panel.columns):
        for _, r in panel[(panel["fatal_accidents"] == 0) & (panel["fatalities"] > 0)].iterrows():
            found.append({"year": int(r["year"]), "subsidiary": r["subsidiary"],
                          "rule": "fatalities_without_fatal_accident",
                          "detail": f"fatal_accidents=0, fatalities={r['fatalities']:g}"})
    return pd.DataFrame(found, columns=["year", "subsidiary", "rule", "detail"])


def eligibility_status(panel: pd.DataFrame, eligible: pd.DataFrame) -> pd.DataFrame:
    """Mark each panel row as policy-eligible or not, and flag value mismatches."""
    ok = eligible[eligible["target_eligibility_status"] == ELIGIBLE_STATUS]
    ok = ok.rename(columns={"entity_name": "subsidiary", "reporting_year": "year",
                            "fatal_accidents": "eligible_fatal_accidents"})
    out = panel[["year", "subsidiary", "fatal_accidents"]].merge(
        ok[["year", "subsidiary", "eligible_fatal_accidents"]], on=["year", "subsidiary"], how="left")
    out["policy_eligible"] = out["eligible_fatal_accidents"].notna()
    out["value_matches_eligible"] = (~out["policy_eligible"]) | (
        out["fatal_accidents"] == out["eligible_fatal_accidents"])
    return out


def expanded_source_disagreements(panel: pd.DataFrame, expanded: pd.DataFrame) -> pd.DataFrame:
    """Rows whose fatal-accident count disagrees with the expanded dataset.

    For 2017+ the enhanced panel takes fatal accidents from the verification
    ledger but fatalities / serious accidents / serious injuries from the
    expanded dataset, so a disagreement there means the row splices measures
    from different source editions (or from a mis-mapped year). Earlier years
    are plain source conflicts.
    """
    exp = expanded.rename(columns={"entity_name": "subsidiary", "fatal_accidents": "expanded_fatal_accidents"})
    exp = exp[exp["subsidiary"].isin(panel["subsidiary"].unique())]
    out = panel.merge(exp[["year", "subsidiary", "expanded_fatal_accidents"]], on=["year", "subsidiary"], how="inner")
    out = out[out["expanded_fatal_accidents"].notna() & (out["fatal_accidents"] != out["expanded_fatal_accidents"])]
    return out[["year", "subsidiary", "fatal_accidents", "expanded_fatal_accidents"]].reset_index(drop=True)


def check_panel(panel_path: Path = ENHANCED_PANEL_PATH) -> dict:
    panel = pd.read_csv(panel_path)
    status = eligibility_status(panel, pd.read_csv(ELIGIBLE_PATH))
    disagreements = expanded_source_disagreements(panel, pd.read_csv(EXPANDED_PATH)) if EXPANDED_PATH.exists() else pd.DataFrame()
    return {
        "panel": str(panel_path.relative_to(ROOT)) if panel_path.is_relative_to(ROOT) else str(panel_path),
        "rows": len(panel),
        "logical_violations": logical_violations(panel),
        "eligibility": status,
        "expanded_source_disagreements": disagreements,
    }


def main(argv: list[str]) -> int:
    result = check_panel(Path(argv[1]) if len(argv) > 1 else ENHANCED_PANEL_PATH)
    status = result["eligibility"]
    print(f"Panel: {result['panel']} ({result['rows']} rows)")
    print(f"Policy-eligible rows: {int(status.policy_eligible.sum())}/{len(status)}")
    print(f"Eligible rows whose value differs from the eligible table: {int((~status.value_matches_eligible).sum())}")
    print("Ineligible rows by year:", status[~status.policy_eligible].groupby("year").size().to_dict())
    print(f"\nLogical violations: {len(result['logical_violations'])}")
    if len(result["logical_violations"]):
        print(result["logical_violations"].to_string(index=False))
    print(f"\nFatal-accident disagreements with the expanded dataset: {len(result['expanded_source_disagreements'])}")
    if len(result["expanded_source_disagreements"]):
        print(result["expanded_source_disagreements"].to_string(index=False))
    return 1 if len(result["logical_violations"]) or (~status.value_matches_eligible).any() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
