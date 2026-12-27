"""Tests for the serious-accident / serious-injury eligibility view.

Small hand-built frames below are test fixtures, not research data.
"""
import pandas as pd

from ml.sa_si_eligibility import (
    ELIGIBLE, conflict_register, eligibility_view, load_evidence, predictor_coverage,
    revision_direction,
)


def _evidence(rows):
    return pd.DataFrame(rows, columns=["reporting_year", "entity_name", "measure", "source_edition",
                                       "edition_year", "publisher", "source_value_numeric",
                                       "final_decision_status"])


def test_eligibility_requires_every_edition_eligible_and_applies_year_overrides():
    ev = _evidence([
        (2008, "AAA", "serious_accidents", "DGMS AR 2012", 2012, "DGMS", 5, ELIGIBLE),
        (2009, "AAA", "serious_accidents", "DGMS AR 2012", 2012, "DGMS", 6, ELIGIBLE),
        (2009, "AAA", "serious_accidents", "MoC AR 2010", 2010, "Ministry of Coal", 7, "unresolved_conflict"),
        (2023, "AAA", "serious_accidents", "MoC AR 2024", 2024, "Ministry of Coal", 4, ELIGIBLE),
    ])
    view = eligibility_view(ev, "serious_accidents").set_index("reporting_year")
    assert view.loc[2008, "status"] == "eligible" and view.loc[2008, "value"] == 5
    assert view.loc[2009, "status"].startswith("excluded: unresolved_conflict")
    assert pd.isna(view.loc[2009, "value"])
    assert view.loc[2023, "status"].startswith("excluded: subject to DGMS reconciliation")


def test_conflict_register_orders_editions_and_flags_publisher_mix():
    ev = _evidence([
        (2006, "AAA", "serious_injuries", "DGMS AR 2012", 2012, "DGMS", 9, "unresolved_conflict"),
        (2006, "AAA", "serious_injuries", "DGMS AR 2006", 2006, "DGMS", 7, "unresolved_conflict"),
        (2010, "AAA", "serious_injuries", "MoC AR 2011", 2011, "Ministry of Coal", 3, "unresolved_conflict"),
        (2010, "AAA", "serious_injuries", "DGMS AR 2012", 2012, "DGMS", 3, ELIGIBLE),
    ])
    reg = conflict_register(ev)
    assert len(reg) == 1  # 2010 editions agree
    row = reg.iloc[0]
    assert (row.earliest_value, row.latest_value, row.latest_minus_earliest) == (7, 9, 2)
    assert not row.cross_organisation
    assert revision_direction(reg).set_index("measure").loc["serious_injuries", "later_higher"] == 1


def test_project_sa_si_views_match_audit_counts():
    """Pins the 2026-10-28 SA/SI verification results."""
    ev = load_evidence()
    views = {m: eligibility_view(ev, m) for m in ["fatal_accidents", "serious_accidents", "serious_injuries"]}
    eligible = {m: int((v.status == "eligible").sum()) for m, v in views.items()}
    assert eligible == {"fatal_accidents": 103, "serious_accidents": 91, "serious_injuries": 100}
    for v in views.values():
        assert not v.duplicated(["reporting_year", "subsidiary"]).any()
        assert v[v.status == "eligible"].value.notna().all()
    cov = predictor_coverage(views)
    assert len(cov) == 110 and int(cov.has_lag_fa.sum()) == 87 and int(cov.has_lag_fa_sa_si.sum()) == 77
