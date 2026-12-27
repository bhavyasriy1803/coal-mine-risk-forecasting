"""Tests for fatal-accident target table v3 (source-policy Amendment A2)."""
import hashlib

import pandas as pd
import pytest

from ml.build_target_v2 import OUT as V2_DIR, V1
from ml.build_target_v3 import ADMITTED, OUT, a2_decisions, build, sanket_values, SANKET_DIR
from ml.india_policy_target_pipeline import make_exact_lag_samples
from ml.sa_si_eligibility import load_evidence

V1_SHA256 = "ad3b47f03941aadf85ffcc4f8b18ccdb5d7698f72770e89e493ed88b29f9c236"
V2_SHA256 = "4c75654f89ccddaacfb76c67f40964cb5fa47a084b422bc6f7221cab46589947"


@pytest.fixture(scope="module")
def tables():
    return pd.read_csv(V2_DIR / "fatal_accident_target_table.csv"), pd.read_csv(OUT / "fatal_accident_target_table.csv")


def test_v1_and_v2_files_untouched():
    assert hashlib.sha256(V1.read_bytes()).hexdigest() == V1_SHA256
    assert hashlib.sha256((V2_DIR / "fatal_accident_target_table.csv").read_bytes()).hexdigest() == V2_SHA256


def test_v2_rows_kept_except_the_approved_supersession(tables):
    v2, v3 = tables
    kept = v3[v3.admitted_by.isin(["v1_rules", "amendment_A1"])].drop(columns="superseded_value")
    expected = v2[~((v2.reporting_year == 2016) & (v2.entity_name == "WCL"))]
    assert kept.sort_values("observation_id").reset_index(drop=True).equals(expected.sort_values("observation_id").reset_index(drop=True))
    wcl = v3[(v3.reporting_year == 2016) & (v3.entity_name == "WCL")].iloc[0]
    assert (wcl.fatal_accidents, wcl.superseded_value, wcl.admitted_by) == (6, 5, "amendment_A2_supersedes_v1")


def test_v3_scope_and_counts(tables):
    _, v3 = tables
    assert len(v3) == 186 and not v3.duplicated(["entity_id", "reporting_year"]).any()
    added = v3[v3.admitted_by == "amendment_A2"]
    assert len(added) == 43 and added.reporting_year.between(2016, 2022).all()
    assert "NEC" not in set(added.entity_name)              # NEC not admitted from SANKET
    assert added.target_eligibility_status.eq(ADMITTED).all()
    assert len(make_exact_lag_samples(v3.drop(columns=["admitted_by", "superseded_value"]))) == 175


def test_unapproved_conflict_stops_the_build(tables):
    v2, _ = tables
    tampered = v2.copy()
    row = tampered.index[(tampered.reporting_year == 2018) & (tampered.entity_name == "CCL")][0]
    tampered.loc[row, "fatal_accidents"] += 1
    manifest = pd.read_csv(SANKET_DIR / "sanket_source_manifest.csv").iloc[0]
    with pytest.raises(ValueError, match="Unapproved conflict"):
        build(tampered, a2_decisions(load_evidence(), sanket_values()), manifest)


def test_approved_other_measure_supersessions_applied_and_recorded():
    from ml.build_target_v3 import APPROVED_SUPERSESSIONS
    assert pd.read_csv(OUT / "other_measure_conflicts_pending_decision.csv").empty
    views = pd.read_csv(OUT / "other_outcome_views_v3.csv")
    sup = views[views.superseded_value.notna()]
    assert len(sup) == 11 and sup.year.eq(2016).all()
    for r in sup.itertuples():
        assert APPROVED_SUPERSESSIONS[(r.year, r.subsidiary, r.measure)] == (r.superseded_value, r.value)
    ecl = views[(views.measure == "serious_injuries") & (views.year == 2016) & (views.subsidiary == "ECL")].iloc[0]
    assert (ecl.value, ecl.superseded_value) == (20, 44)
    assert views.loc[views.superseded_value.isna() & views.status.str.startswith("eligible"), "status"].ne(
        "eligible_complete_year_dgms_statutory_precedence_A2_supersedes_moc_only").all()
