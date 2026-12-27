"""Tests for SHAP explanations (target v3) and the DGMS SANKET cause-wise tables."""
import json

import pandas as pd
import pytest

from ml.build_target_v3 import OUT as V3_DIR
from ml.evaluation.evaluate_v3 import samples_and_history
from ml.explainability.shap_v3 import NUMERIC, OUT as SHAP_DIR, explain, make_model
from ml.sanket_panel import DIR as SANKET_DIR

CAUSES = {"Dumpers", "Explosives", "Fall of Objects", "Fall of Persons", "Fall of Roof", "Fall of Sides",
          "Other Machinery", "Other causes", "Rope Haulage", "Trucks"}


@pytest.fixture(scope="module")
def causes():
    return pd.read_csv(SANKET_DIR / "sanket_cause_tables_2016_2022.csv")


def test_cause_tables_pass_every_arithmetic_check(causes):
    checks = pd.read_csv(SANKET_DIR / "sanket_cause_table_checks.csv")
    assert len(checks) == 812 and checks.result.eq("pass").all()
    for t in ("fatal", "serious"):
        assert set(causes[(causes.table == t) & (causes.row_type == "cause")].label) == CAUSES


def test_cause_totals_equal_the_company_statement(causes):
    """X.5 / X.6 TOTAL rows must equal the company statement X.2 extracted separately."""
    panel = pd.read_csv(SANKET_DIR / "sanket_subsidiary_year_candidate_2016_2022.csv")
    panel = panel[panel.company_table_status == "listed"].set_index(["year", "subsidiary"])
    tot = causes[causes.row_type == "total"]
    for t, field in (("fatal", "fatal_accidents"), ("serious", "serious_accidents")):
        got = tot[tot.table == t].set_index(["reference_year", "company"]).accidents
        for key, value in panel[field].items():
            assert got[key] == value


def test_shap_values_add_up_and_use_only_earlier_years():
    roll = pd.read_csv(SHAP_DIR / "shap_rolling_2010_2022.csv")
    future = pd.read_csv(SHAP_DIR / "shap_outlook_2023.csv")
    assert len(roll) == 99 and roll.additivity_error.max() < 1e-6 and future.additivity_error.max() < 1e-6
    s, _ = samples_and_history(V3_DIR, "other_outcome_views_v3.csv")
    s = s.dropna(subset=NUMERIC)
    for year, n in roll.groupby("year").n_train.first().items():
        assert n == int((s.year < year).sum())  # model and background from earlier years only
    assert set(future.subsidiary_name) == {"BCCL", "CCL", "ECL", "MCL", "NCL", "SECL", "WCL"}  # NEC lacks 2022 values


def test_shap_model_matches_the_evaluated_model():
    m = json.loads((SHAP_DIR / "manifest.json").read_text())["relation_to_evaluated_model"]
    assert m["rows_compared"] == 99 and m["rows_identical"] == 95
    assert abs(m["mae_this_model_raw_inputs"] - m["mae_evaluated_scaled_inputs"]) < 0.01


def test_saved_shap_values_reproduce():
    s, _ = samples_and_history(V3_DIR, "other_outcome_views_v3.csv")
    s = s.dropna(subset=NUMERIC).reset_index(drop=True)
    train, test = s[s.year < 2018], s[s.year == 2018]
    model = make_model().fit(train[["subsidiary"] + NUMERIC], train.fatal_accidents)
    fresh = explain(model, train, test).reset_index(drop=True)
    saved = pd.read_csv(SHAP_DIR / "shap_rolling_2010_2022.csv")
    saved = saved[saved.year == 2018].reset_index(drop=True)
    for c in ["base_value", "subsidiary"] + NUMERIC:
        assert (fresh[c] - saved[c]).abs().max() < 1e-9


def test_future_causes_split_the_outlook_exactly():
    from fastapi.testclient import TestClient
    from backend.india_app import app
    client = TestClient(app)
    outlook = {r["subsidiary"]: r for r in client.get("/api/india/outlook?target_year=2025").json()["subsidiaries"]}
    for sub in ("CIL", "SECL", "NCL"):
        d = client.get(f"/api/india/future-causes?target_year=2025&subsidiary={sub}").json()
        assert set(r["label"] for r in d["causes"]) == CAUSES
        assert abs(sum(r["expected_fatal_accidents"] for r in d["causes"]) - d["expected_fatal_accidents"]) < 0.05
        assert abs(sum(r["past_share_pct"] for r in d["causes"]) - 100) < 0.5
        if sub != "CIL":
            assert d["expected_fatal_accidents"] == outlook[sub]["expected_fatal_accidents"]
    cil = client.get("/api/india/future-causes?target_year=2025&subsidiary=CIL").json()
    assert "NEC" not in cil["subsidiaries_included"]  # no prediction for NEC, so it is not split
    assert client.get("/api/india/future-causes?target_year=2025&subsidiary=NEC").json()["status"] == "insufficient data"


def test_cause_trends_use_cil_totals_and_an_exact_test(causes):
    from fastapi.testclient import TestClient
    from backend.india_app import app
    t = TestClient(app).get("/api/india/cause-trends").json()
    cil = causes[(causes.table == "fatal") & (causes.row_type == "cause") & (causes.company == "CIL")]
    dumpers = next(r for r in t["trends"] if r["label"] == "Dumpers")
    early = cil[(cil.label == "Dumpers") & cil.reference_year.between(2016, 2018)].accidents.sum()
    assert dumpers["avg_2016_2018"] == round(early / 3, 1)
    assert all(r["direction"] == "no clear change" for r in t["trends"] if r["p_value"] >= 0.05)
