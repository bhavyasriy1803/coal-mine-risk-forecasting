"""Tests for the active source-policy Indian hindcast and API."""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from fastapi.testclient import TestClient

from backend.india_app import app
from ml.india_policy_target_pipeline import load_target, make_exact_lag_samples, SUBS

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "indian_coal_safety_data/capstone_submission_policy_target_v1_20261027"


def test_target_uses_only_policy_eligible_subsidiary_years():
    target = load_target()
    assert len(target) == 110
    assert target.entity_name.nunique() == 8
    assert set(target.entity_name) == set(SUBS)
    assert set(target.aggregation_level) == {"CIL subsidiary"}
    assert target.target_measure.eq("fatal_accidents").all()
    assert not target.duplicated(["entity_id", "reporting_year"]).any()
    assert target.target_eligibility_status.eq("eligible_complete_year_nonconflicting").all()


def test_samples_require_exact_adjacent_eligible_years():
    samples = make_exact_lag_samples(load_target())
    assert len(samples) == 87
    test = samples[samples.target_year.between(2007, 2009)]
    assert len(test) == 23
    assert test.groupby("target_year").size().to_dict() == {2007: 7, 2008: 8, 2009: 8}
    lookup = load_target().set_index(["reporting_year", "entity_id"])
    for row in samples.itertuples():
        assert row.lag1_fatal_accidents == lookup.loc[
            (row.target_year - 1, lookup_entity_id(row.subsidiary, lookup)), "fatal_accidents"
        ]


def lookup_entity_id(subsidiary, lookup):
    # IDs are stable and map to CIL_SUB_<subsidiary> in the eligible table.
    return f"CIL_SUB_{subsidiary}"


def test_saved_hindcast_results_are_finite_and_provenance_linked():
    metrics = pd.read_csv(OUT / "model_comparison.csv")
    assert set(metrics.model) == {
        "Persistence (prior-year count)",
        "Training-period global mean",
        "Pooled Poisson (subsidiary + prior-year count)",
    }
    assert metrics.n_test_observations.eq(23).all()
    assert np.isfinite(metrics[["mae", "rmse", "mean_poisson_deviance"]].to_numpy()).all()
    predictions = pd.read_csv(OUT / "out_of_time_predictions.csv")
    assert len(predictions) == 23
    assert predictions.target_year.isin([2007, 2008, 2009]).all()
    assert predictions.feature_observation_id.notna().all()
    assert predictions.target_observation_id.notna().all()
    assert predictions.poisson_expected_count.ge(0).all()
    explanations = pd.read_csv(OUT / "hindcast_feature_contributions.csv")
    assert set(explanations.method) == {"Poisson coefficient decomposition; not SHAP"}


def test_india_api_uses_policy_target_and_serves_hindcasts_only():
    """Active API serves target v3 (policy incl. Amendments A1, A2), hindcasts and a calibrated outlook."""
    client = TestClient(app)
    health = client.get("/api/india/health")
    assert health.status_code == 200
    assert health.json()["panel_available"] is True
    assert health.json()["model_available"] is True
    assert health.json()["target_table"] == "fatal_accident_target_table_v3_20261028"
    overview = client.get("/api/india/overview")
    assert overview.status_code == 200
    panel = overview.json()["panel"]
    assert panel["rows"] == 186 and panel["last_year"] == 2022
    assert panel["admitted_by"] == {"v1_rules": 109, "amendment_A1": 33, "amendment_A2": 43, "amendment_A2_supersedes_v1": 1}
    assert panel["longest_run_7_or_more"] == [2006, 2022]
    assert overview.json()["mine_level"]["rows"] == 502
    yearly = {r["reporting_year"]: r for r in overview.json()["yearly"]}
    assert yearly[2005]["subsidiaries"] == 6 and yearly[2005]["fatal_accidents"] is None  # no partial-coverage totals
    assert yearly[2016]["subsidiaries"] == 8 and yearly[2016]["fatal_accidents"] is not None
    info = client.get("/api/india/model-info")
    assert info.status_code == 200
    assert info.json()["eligible_target_rows"] == 186
    assert info.json()["current_forecast_available"] is False and info.json()["outlook_available"] is True
    assert info.json()["causality_claim"] is False
    assert {"mae", "rmse", "poisson_deviance"} <= set(info.json()["count_metrics"][0])
    series = client.get("/api/india/company-series", params={"subsidiary": "WCL"})
    assert series.status_code == 200
    wcl = {r["year"]: r for r in series.json()["records"]}
    assert wcl[2016]["fatal_accidents"] == 6  # approved A2 supersession
    assert wcl[2012]["manshifts_total"] == 12330102

    result = client.post("/api/india/hindcast", json={"subsidiary": "BCCL", "forecast_year": 2016})
    assert result.status_code == 200, result.text
    data = result.json()
    assert data["hindcast"] is True
    assert data["observed_fatal_accidents"] == 11 and data["persistence_baseline"] == 7
    assert data["range_90pct"][0] <= data["model_expected_count"] <= data["range_90pct"][1]
    assert data["explanation"]["method"].startswith("Poisson model with exposure offset")
    assert "not causes" in data["explanation"]["interpretation"]
    for sub in ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL"]:
        for year in range(2013, 2017):
            assert client.post("/api/india/hindcast", json={"subsidiary": sub, "forecast_year": year}).status_code == 200

    # Negative cases
    assert client.post("/api/india/hindcast", json={"subsidiary": "BCCL", "forecast_year": 2023}).status_code == 422
    assert client.post("/api/india/hindcast", json={"subsidiary": "XYZ", "forecast_year": 2014}).status_code == 422
    current = client.post("/api/india/predict", json={"subsidiary": "BCCL"})
    assert current.status_code == 409 and "Risk Outlook" in current.json()["detail"]


def test_risk_profile_labels_only_when_interval_excludes_average():
    client = TestClient(app)
    profile = client.get("/api/india/risk-profile").json()
    cil = profile["cil_rate_per_million_manshifts"]
    assert cil == pytest.approx(0.579, abs=5e-4)
    below = [s["subsidiary"] for s in profile["subsidiaries"] if s["comparison"] == "below CIL average"]
    assert below == ["MCL"]
    for s in profile["subsidiaries"]:
        if s["comparison"] == "above CIL average":
            assert s["ci95_low"] > cil
        elif s["comparison"] == "below CIL average":
            assert s["ci95_high"] < cil
        else:
            assert s["ci95_low"] <= cil <= s["ci95_high"]


def test_exposure_scenario_scales_rate_and_disclaims_causality():
    client = TestClient(app)
    r = client.post("/api/india/exposure-scenario", json={"subsidiary": "ECL", "manshifts_million": 10}).json()
    assert r["expected_fatal_accidents"] == pytest.approx(r["rate_per_million_manshifts"] * 10, abs=0.02)
    assert "does not estimate the effect of any safety measure" in r["interpretation"]
    assert client.post("/api/india/exposure-scenario", json={"subsidiary": "ECL", "manshifts_million": 0}).status_code == 422


def test_outlook_uses_last_three_eligible_years_and_flags_thin_data():
    client = TestClient(app)
    o = client.get("/api/india/outlook", params={"target_year": 2023}).json()
    assert o["data_end_year"] == 2022 and o["horizon_years"] == 1
    subs = {s["subsidiary"]: s for s in o["subsidiaries"]}
    assert subs["SECL"]["eligible_years_used"] == [2020, 2021, 2022]
    assert subs["SECL"]["expected_fatal_accidents"] == pytest.approx(sum(subs["SECL"]["values_used"]) / 3, abs=0.01)
    assert subs["SECL"]["range_90pct"][0] <= subs["SECL"]["expected_fatal_accidents"] <= subs["SECL"]["range_90pct"][1]
    assert subs["NEC"]["status"] == "insufficient data" and subs["NEC"]["expected_fatal_accidents"] is None
    assert o["evidence"]["historical_mae_at_this_horizon"] == pytest.approx(2.152)
    assert any("not a safety rating" in c for c in o["caveats"])
    assert client.get("/api/india/outlook", params={"target_year": 2026}).json()["horizon_years"] == 4
    assert client.get("/api/india/outlook", params={"target_year": 2027}).status_code == 422
    assert client.get("/api/india/outlook", params={"target_year": 2022}).status_code == 422


def test_causes_endpoint_reports_dgms_causes_as_printed():
    client = TestClient(app)
    r = client.get("/api/india/causes", params={"subsidiary": "CIL", "table": "fatal"}).json()
    assert r["total_accidents"] == 255 and r["years"] == [2016, 2022]
    assert sum(c["accidents"] for c in r["causes"]) == r["total_accidents"]
    assert sum(r["by_place"].values()) == r["total_accidents"]
    assert "not a prediction" in r["interpretation"]
    secl = client.get("/api/india/causes", params={"subsidiary": "SECL"}).json()
    assert secl["total_accidents"] == 65  # equals SANKET company statements 2016-2022
    assert client.get("/api/india/causes", params={"table": "other"}).status_code == 422
    assert client.get("/api/india/causes", params={"subsidiary": "XYZ"}).status_code == 422


def test_shap_endpoints_add_up_and_carry_the_caution():
    client = TestClient(app)
    g = client.get("/api/india/shap/global").json()
    assert len(g["importance"]) == 4 and g["max_additivity_error"] < 1e-6
    assert "not evidence that a factor causes accidents" in g["caution"]
    x = client.get("/api/india/shap", params={"subsidiary": "SECL", "year": 2023}).json()
    assert x["kind"].startswith("outlook") and x["actual"] is None
    assert x["base_value"] + sum(c["contribution"] for c in x["contributions"]) == pytest.approx(x["prediction"], abs=0.01)
    h = client.get("/api/india/shap", params={"subsidiary": "BCCL", "year": 2015}).json()
    assert h["kind"] == "hindcast" and isinstance(h["actual"], int)
    assert client.get("/api/india/shap", params={"subsidiary": "NEC", "year": 2023}).status_code == 404
    assert client.get("/api/india/shap", params={"subsidiary": "SECL", "year": 2009}).status_code == 422
