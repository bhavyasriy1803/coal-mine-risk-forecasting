"""Tests for the read-only Indian panel integrity checks.

Small hand-built frames below are test fixtures, not research data.
"""
import pandas as pd

from ml.data_integrity import (
    ELIGIBLE_PATH, ELIGIBLE_STATUS, ENHANCED_PANEL_PATH, check_panel,
    eligibility_status, expanded_source_disagreements, logical_violations,
)


def _panel(rows):
    return pd.DataFrame(rows, columns=["year", "subsidiary", "fatal_accidents", "fatalities",
                                       "serious_accidents", "serious_injuries"])


def test_logical_violations_flags_impossible_rows_and_ignores_missing():
    panel = _panel([
        (2020, "AAA", 2, 3, 4, 5),        # consistent
        (2021, "AAA", 2, 1, 4, 5),        # fewer fatalities than fatal accidents
        (2022, "AAA", 1, 4, 4, 3),        # fewer injuries than serious accidents
        (2023, "AAA", 2, None, 4, None),  # missing values are not tested
        (2024, "AAA", 0, 2, 0, 0),        # deaths with no fatal accident
    ])
    found = logical_violations(panel)
    assert found[["year", "rule"]].values.tolist() == [
        [2021, "fatalities_below_fatal_accidents"],
        [2022, "serious_injuries_below_serious_accidents"],
        [2024, "fatalities_without_fatal_accident"],
    ]


def test_eligibility_status_marks_rows_and_value_mismatches():
    panel = _panel([(2000, "AAA", 3, 3, 1, 1), (2001, "AAA", 4, 4, 1, 1), (2002, "AAA", 5, 5, 1, 1)])
    eligible = pd.DataFrame({
        "entity_name": ["AAA", "AAA", "AAA"], "reporting_year": [2000, 2001, 2002],
        "fatal_accidents": [3, 9, 5],
        "target_eligibility_status": [ELIGIBLE_STATUS, ELIGIBLE_STATUS, "excluded_source_conflict"],
    })
    status = eligibility_status(panel, eligible)
    assert status.policy_eligible.tolist() == [True, True, False]
    assert status.value_matches_eligible.tolist() == [True, False, True]


def test_expanded_source_disagreements_detects_conflicts():
    panel = _panel([(2022, "AAA", 0, 4, 1, 1), (2023, "AAA", 2, 2, 1, 1)])
    expanded = pd.DataFrame({"year": [2022, 2023], "entity_name": ["AAA", "AAA"], "fatal_accidents": [5, 2]})
    assert expanded_source_disagreements(panel, expanded)[["year", "expanded_fatal_accidents"]].values.tolist() == [[2022, 5]]


def test_eligible_target_table_is_internally_consistent():
    eligible = pd.read_csv(ELIGIBLE_PATH)
    assert len(eligible) == 110
    assert eligible.target_eligibility_status.eq(ELIGIBLE_STATUS).all()


def test_enhanced_panel_audit_findings_are_reproducible():
    """Pins the 2026-10-28 audit findings for the superseded 200-row panel."""
    result = check_panel(ENHANCED_PANEL_PATH)
    assert result["rows"] == 200
    assert int(result["eligibility"].policy_eligible.sum()) == 110
    assert result["eligibility"].value_matches_eligible.all()
    assert len(result["logical_violations"]) == 10
    assert result["logical_violations"].year.isin([2017, 2021, 2022]).all()
    disagreements = result["expanded_source_disagreements"]
    assert len(disagreements) == 12
    assert (disagreements.year >= 2017).sum() == 10  # rows that splice source editions
