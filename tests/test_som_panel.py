"""Tests for the DGMS Statistics of Mines Vol. I extraction and candidate panel."""
import pandas as pd

from ml.som_panel import CELLS, SOM_DIR, build_panel


def _cells():
    return pd.read_csv(CELLS, dtype={"value_as_printed": str})


def test_arithmetic_checks_pass_except_documented_source_inconsistency():
    checks = pd.read_csv(SOM_DIR / "som_vol1_arithmetic_checks.csv")
    fails = checks[checks.result != "pass"]
    assert len(checks) == 319
    assert fails[["reference_year", "entity_name", "statement"]].values.tolist() == [[2013, "SECL", "1.5"]]


def test_unlisted_and_dash_values_are_never_zero():
    panel = build_panel(_cells())
    nec = panel.set_index(["year", "subsidiary"])
    for year in (2013, 2015):  # NEC absent from Statement 5.7a
        assert nec.loc[(year, "NEC"), "accidents_status"] == "not_listed"
        assert pd.isna(nec.loc[(year, "NEC"), "fatal_accidents"])
    assert panel[panel.subsidiary == "NCL"].manshifts_belowground.isna().all()  # printed "--"
    assert (panel[panel.year == 2015].gassy_status == "statement_not_published_ownerwise").all()


def test_panel_shape_and_spot_values_from_visually_checked_pages():
    panel = build_panel(_cells()).set_index(["year", "subsidiary"])
    assert len(panel) == 48 and not panel.index.duplicated().any()
    # DGMS SOM 2012 Statement 5.7a (PDF p125) and 2013 Statement 1.5 (PDF p21), both rendered and read.
    assert panel.loc[(2012, "BCCL"), ["fatal_accidents", "serious_accidents", "killed_total",
                                      "seriously_injured_total"]].tolist() == [12, 31, 12, 33]
    assert panel.loc[(2013, "SECL"), "manshifts_total"] == 17549344  # printed total kept as printed
