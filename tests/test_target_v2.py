"""Tests for fatal-accident target table v2 (source-policy Amendment A1)."""
import hashlib

import pandas as pd
import pytest

from ml.build_target_v2 import ADMITTED, OUT, V1, a1_decisions, build, som_values
from ml.india_policy_target_pipeline import make_exact_lag_samples
from ml.sa_si_eligibility import load_evidence

V1_SHA256 = "ad3b47f03941aadf85ffcc4f8b18ccdb5d7698f72770e89e493ed88b29f9c236"


@pytest.fixture(scope="module")
def tables():
    return pd.read_csv(V1), pd.read_csv(OUT / "fatal_accident_target_table.csv")


def test_v1_file_is_untouched_and_preserved_inside_v2(tables):
    v1, v2 = tables
    assert hashlib.sha256(V1.read_bytes()).hexdigest() == V1_SHA256
    kept = v2[v2.admitted_by == "v1_rules"].drop(columns="admitted_by")
    assert kept.sort_values("observation_id").reset_index(drop=True).equals(
        v1.sort_values("observation_id").reset_index(drop=True))


def test_v2_keys_values_and_amendment_scope(tables):
    _, v2 = tables
    assert len(v2) == 143 and not v2.duplicated(["entity_id", "reporting_year"]).any()
    assert v2.fatal_accidents.ge(0).all()
    added = v2[v2.admitted_by == "amendment_A1"]
    assert len(added) == 33
    assert added.reporting_year.between(2010, 2015).all()  # A1 only where a SOM edition is held
    assert added.target_eligibility_status.eq(ADMITTED).all()
    assert added.source_table.eq("Statement 5.7a").all() and added.source_url.str.startswith("https://www.dgms.gov.in/").all()
    assert v2.groupby("reporting_year").size().loc[2010:2015].eq(8).all()


def test_build_rejects_a_som_value_that_contradicts_v1(tables):
    v1, _ = tables
    decisions = a1_decisions(load_evidence(), som_values())
    tampered = v1.copy()
    row = tampered.index[(tampered.reporting_year == 2013) & (tampered.entity_name == "CCL")][0]
    tampered.loc[row, "fatal_accidents"] += 1
    with pytest.raises(ValueError, match="contradicts SOM"):
        build(tampered, decisions)


def test_nonprovisional_dgms_disagreement_blocks_admission():
    evidence = pd.DataFrame([{"reporting_year": 2010, "entity_name": "AAA", "measure": "fatal_accidents",
                              "source_edition": "DGMS Annual Report 2012", "publisher": "DGMS",
                              "source_value_numeric": 5.0, "final_decision_status": "unresolved_conflict"}])
    som = pd.DataFrame([{"year": 2010, "subsidiary": "AAA", "measure": "fatal_accidents", "som_value": 6,
                         "pdf_page": 1, "source_file_path": "x", "source_url": "u", "sha256": "s"}])
    assert a1_decisions(evidence, som).a1_status.iloc[0] == "unresolved_conflict_nonprovisional_dgms"


def test_exact_lag_samples_grow_from_87_to_130(tables):
    v1, v2 = tables
    assert len(make_exact_lag_samples(v1)) == 87
    assert len(make_exact_lag_samples(v2.drop(columns="admitted_by"))) == 130
