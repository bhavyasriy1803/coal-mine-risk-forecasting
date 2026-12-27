"""Tests for the seven hypothesis tests (ml/analysis/hypothesis_tests.py)."""
import json

import numpy as np
import pandas as pd
import pytest

from ml.analysis import hypothesis_tests as ht
from ml.evaluation.evaluate_v3 import OUT as EVAL_DIR


@pytest.fixture(scope="module")
def saved():
    return pd.read_csv(ht.OUT / "hypothesis_results.csv").set_index("id")


def test_all_seven_hypotheses_saved_with_a_decision(saved):
    assert list(saved.index) == [f"H{i}" for i in range(1, 8)]
    assert set(saved.decision) <= {"Supported", "Not supported"}
    assert saved.drop(index="H6").p_holm.notna().all() and pd.isna(saved.loc["H6", "p_holm"])


def test_saved_results_reproduce():
    fresh = {f.__name__: f() for f in (ht.h1_trend, ht.h2_subsidiary_rates, ht.h3_warning_signal, ht.h4_causes,
                                         ht.h5_prediction_accuracy, ht.h6_calibration, ht.h7_place)}
    saved = {r["id"]: r for r in json.loads((ht.OUT / "hypothesis_details.json").read_text())}
    for r in fresh.values():
        assert r["p_value"] == pytest.approx(saved[r["id"]]["p_value"], rel=1e-9)


def test_holm_matches_the_step_down_definition():
    adj = ht.holm({"a": 0.01, "b": 0.04, "c": 0.03})
    assert adj == pytest.approx({"a": 0.03, "c": 0.06, "b": 0.06})


def test_poisson_fit_recovers_a_known_slope_on_synthetic_data():
    """Synthetic data, used only to check the fitting routine."""
    rng = np.random.default_rng(0)
    x = rng.uniform(-1, 1, 4000)
    y = rng.poisson(np.exp(1.0 + 0.5 * x))
    fit = ht.poisson_fit(np.column_stack([np.ones_like(x), x]), y)
    assert fit["beta"] == pytest.approx([1.0, 0.5], abs=0.05)


def test_trend_uses_only_years_with_all_eight_subsidiaries():
    t = pd.read_csv(ht.TARGET)
    complete = t.groupby("reporting_year").entity_name.nunique().eq(8).sum()
    totals = ht.complete_year_totals()
    assert (totals.measure == "fatal_accidents").sum() == complete


def test_cause_and_place_tables_use_cil_totals():
    causes, places = ht._cil_table("cause"), ht._cil_table("place")
    assert causes.fatal.sum() == places.fatal.sum() == 255   # SANKET CIL fatal accidents, 2016-2022
    assert causes.serious.sum() == places.serious.sum()


def test_calibration_matches_the_evaluation_file():
    cal = pd.read_csv(EVAL_DIR / "outlook_interval_calibration.csv").set_index("nominal").actual_coverage
    levels = {x["nominal"]: x["coverage"] for x in ht.h6_calibration()["details"]["levels"]}
    assert levels[0.9] == pytest.approx(cal[0.9]) and levels[0.8] == pytest.approx(cal[0.8])


def test_api_serves_the_saved_results():
    from fastapi.testclient import TestClient
    from backend.india_app import app
    d = TestClient(app).get("/api/india/hypotheses").json()
    assert d["total"] == 7 and d["supported"] == sum(h["supported"] for h in d["hypotheses"])
    assert [h["id"] for h in d["hypotheses"]] == [f"H{i}" for i in range(1, 8)]
