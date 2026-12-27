"""Tests for the DGMS SANKET 2016-2022 extraction and candidate panel."""
import pandas as pd
import pytest

from ml.sanket_panel import DIR, candidate_panel, ledger_comparison, national_check


@pytest.fixture(scope="module")
def panel():
    return candidate_panel(pd.read_csv(DIR / "sanket_source_cells_2016_2022.csv", dtype={"statement": str}))


def test_every_cross_check_passes():
    checks = pd.read_csv(DIR / "sanket_cross_checks.csv")
    assert len(checks) == 392
    assert checks.result.eq("pass").all()


def test_back_series_matches_statutory_volumes_2013_2015():
    nat = national_check()
    assert nat.reference_year.tolist() == [2013, 2014, 2015]
    assert nat.filter(like="_match").all().all()


def test_unlisted_nec_is_not_zero_in_company_columns(panel):
    nec = panel[panel.subsidiary == "NEC"]
    assert len(nec) == 7 and nec.company_table_status.eq("not_listed").all()
    assert nec.fatal_accidents.isna().all()                 # company table silent: no value
    assert nec.cause_table_fatal_accidents.eq(0).all()     # cause table prints an explicit 0, kept separately


def test_panel_shape_and_visually_checked_values(panel):
    assert len(panel) == 56 and int((panel.company_table_status == "listed").sum()) == 49
    p = panel.set_index(["year", "subsidiary"])
    # Statement 9.2 (2022, PDF p277) and 7.2 (2020, PDF p203), rendered and read
    assert p.loc[(2022, "SECL"), ["fatal_accidents", "serious_accidents", "killed_total", "seriously_injured_total"]].tolist() == [8, 27, 8, 28]
    assert p.loc[(2020, "ECL"), ["fatal_accidents", "serious_accidents", "killed_total", "seriously_injured_total"]].tolist() == [7, 8, 8, 14]


def test_earlier_audit_transcription_agrees(panel):
    comp = ledger_comparison(panel)
    t = comp.dropna(subset=["earlier_sanket_transcription"])
    assert len(t) == 140 and (t.earlier_sanket_transcription == t.sanket_value).all()
