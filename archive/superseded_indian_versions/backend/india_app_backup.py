"""Standalone Indian-only research prototype API for MineSight.

Run with: venv/bin/uvicorn backend.india_app:app --host 127.0.0.1 --port 8001
This app reads only the policy-eligible Indian target and Indian source CSVs; it does
not import or load the legacy MSHA API, database, or model artifacts.
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


ROOT = Path(__file__).resolve().parents[1]
INDIA = ROOT / "indian_coal_safety_data"
OUT = INDIA / "capstone_submission_policy_target_v1_20261027"
PANEL_PATH = INDIA / "fatal_accident_target_table_v1_20261027/fatal_accident_target_table.csv"
PREDICTIONS_PATH = OUT / "out_of_time_predictions.csv"
METRICS_PATH = OUT / "model_comparison.csv"
MODEL_PATH = OUT / "poisson_hindcast_model.joblib"
MINE_PATH = INDIA / "mine_level/lok_sabha_q181_mine_accidents_2020_2024.csv"
SUBSIDIARIES = ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL"]
TEST_YEARS = [2007, 2008, 2009]


def _json_records(frame: pd.DataFrame) -> list[dict]:
    output = []
    for row in frame.to_dict("records"):
        output.append({key: (None if pd.isna(value) else value.item() if hasattr(value, "item") else value)
                       for key, value in row.items()})
    return output

app = FastAPI(
    title="MineSight India Safety Forecast Research Prototype",
    description="Indian-only policy-eligible fatal-accident hindcasts and source-aware data exploration.",
    version="1.1.0-india-policy-target",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


class ForecastRequest(BaseModel):
    subsidiary: str = Field(..., pattern="^(BCCL|CCL|ECL|MCL|NCL|NEC|SECL|WCL)$")
    forecast_year: Optional[int] = Field(None, ge=2007, le=2009)


def _load_panel() -> pd.DataFrame:
    if not PANEL_PATH.exists():
        raise HTTPException(status_code=503, detail="Policy-eligible Indian target table is unavailable.")
    return pd.read_csv(PANEL_PATH)


def _load_model():
    if not MODEL_PATH.exists():
        raise HTTPException(status_code=503, detail="Policy-target hindcast model is unavailable. Run ml/india_policy_target_pipeline.py.")
    return joblib.load(MODEL_PATH)


@app.get("/api/india/health")
def health():
    return {
        "status": "healthy",
        "application_scope": "Indian coal safety only",
        "model_available": MODEL_PATH.exists(),
        "panel_available": PANEL_PATH.exists(),
        "model_mode": "historical hindcast only; no current-year forecast is supported",
    }


@app.get("/api/india/overview")
def overview():
    panel = _load_panel()
    metrics = pd.read_csv(METRICS_PATH).to_dict("records") if METRICS_PATH.exists() else []
    mine = pd.read_csv(MINE_PATH)
    return {
        "title": "MineSight — Indian Coal Mine Safety",
        "panel": {
            "rows": int(len(panel)),
            "subsidiaries": SUBSIDIARIES,
            "first_year": int(panel.reporting_year.min()),
            "last_year": int(panel.reporting_year.max()),
            "observation_level": "CIL subsidiary-year",
            "target_measure": "fatal accidents (events), not fatalities",
            "eligible_rows": int(len(panel)),
            "complete_years": [1999, 2000, 2001, 2002, 2003, 2004, 2007, 2008, 2009],
        },
        "mine_level": {
            "rows": int(len(mine)),
            "years": sorted(int(y) for y in mine.year.unique()),
            "observation_level": "accident-listed mine/state/year records",
            "zero_event_roster_available": False,
        },
        "metrics": metrics,
        "limitations": [
            "Company/subsidiary results are not mine-level risk predictions.",
            "The 23-row hindcast is a small historical experiment, not a validated current forecast.",
            "Publication dates for lagged historical source values have not been established.",
            "CIL aggregates are excluded from the fitted observations.",
            "The mine-wise parliamentary table does not establish complete mine-year coverage or zero-event mines.",
            "Fatal-accident counts are not exposure-adjusted rates.",
        ],
    }


@app.get("/api/india/companies")
def companies():
    return {"subsidiaries": SUBSIDIARIES}


@app.get("/api/india/company-series")
def company_series(subsidiary: str = Query(..., pattern="^(BCCL|CCL|ECL|MCL|NCL|NEC|SECL|WCL)$")):
    panel = _load_panel()
    rows = panel[panel.entity_name == subsidiary].sort_values("reporting_year").copy()
    rows["subsidiary"] = rows["entity_name"]
    rows["source_document"] = rows["source_document_title"]
    rows["printed_page"] = rows["source_page_locator"]
    rows["source_verification"] = rows["source_verification_status"]
    rows["reporting_status"] = rows["source_status"]
    rows["source_issue_note"] = rows["source_lineage_notes"]
    return {"subsidiary": subsidiary, "records": _json_records(rows)}


@app.get("/api/india/mine-records")
def mine_records(
    year: Optional[int] = None,
    state: Optional[str] = None,
    search: Optional[str] = None,
    limit: int = Query(100, ge=1, le=502),
    offset: int = Query(0, ge=0),
):
    frame = pd.read_csv(MINE_PATH)
    if year is not None:
        frame = frame[frame.year == year]
    if state:
        frame = frame[frame.state.astype(str).str.contains(state, case=False, na=False)]
    if search:
        frame = frame[frame.mine_name.astype(str).str.contains(search, case=False, na=False)]
    total = len(frame)
    records = _json_records(frame.iloc[offset:offset + limit])
    return {"total": int(total), "offset": offset, "limit": limit, "records": records}


@app.get("/api/india/model-info")
def model_info():
    if not METRICS_PATH.exists():
        raise HTTPException(status_code=503, detail="Model evaluation results are not available.")
    return {
        "target": "historical out-of-time fatal-accident count hindcast",
        "unit": "CIL subsidiary-year; eight subsidiaries; CIL aggregate excluded",
        "features": ["subsidiary identity", "previous calendar year's fatal-accident count"],
        "eligible_target_rows": 110,
        "exact_lag_rows": 87,
        "train_years": "2000–2006 target years; 52 exact-lag samples",
        "test_years": "2007–2009 target years; 23 exact-lag samples (7, 8, 8)",
        "test_coverage": {"2007": ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL"], "2008": SUBSIDIARIES, "2009": SUBSIDIARIES},
        "current_forecast_available": False,
        "held_out": "No recent eligible target block; no current-year forecast is offered.",
        "preprocessing": "one-hot subsidiary and standardized lag fitted on training data only",
        "metrics": pd.read_csv(METRICS_PATH).to_dict("records"),
        "explanation_method": "Poisson log-linear coefficient decomposition; not SHAP",
        "evaluation_status": "exploratory historical hindcast; not operationally validated",
        "point_in_time_availability_verified": False,
        "causality_claim": False,
    }


@app.post("/api/india/predict")
def predict(request: ForecastRequest):
    raise HTTPException(status_code=409, detail="Current-year forecasting is not supported by the recent eligible data. Use the historical hindcast endpoint for 2007–2009 exploratory evaluation only.")


@app.post("/api/india/hindcast")
def hindcast(request: ForecastRequest):
    if request.forecast_year is None:
        raise HTTPException(status_code=422, detail="Select a supported historical hindcast year (2007, 2008, or 2009).")
    panel = _load_panel()
    current = panel[(panel.entity_name == request.subsidiary) & (panel.reporting_year == request.forecast_year)]
    previous = panel[(panel.entity_name == request.subsidiary) & (panel.reporting_year == request.forecast_year - 1)]
    if current.empty or previous.empty:
        raise HTTPException(status_code=404, detail="No eligible target and exact prior-year observation exist for this subsidiary and hindcast year.")
    actual_row = current.iloc[0]
    lag_row = previous.iloc[0]
    features = pd.DataFrame([{
        "subsidiary": request.subsidiary,
        "lag1_fatal_accidents": int(lag_row.fatal_accidents),
    }])
    model = _load_model()
    expected = float(model.predict(features)[0])
    pred = model.named_steps["poisson"]
    transformer = model.named_steps["features"]
    transformed = transformer.transform(features)
    transformed_dense = transformed.toarray() if hasattr(transformed, "toarray") else transformed
    contribution = (transformed_dense * pred.coef_)[0]
    names = transformer.get_feature_names_out().tolist()
    effects = [{"feature": name, "contribution_to_log_expected_count": float(value)} for name, value in zip(names, contribution) if abs(float(value)) > 1e-9]
    return {
        "subsidiary": request.subsidiary,
        "forecast_year": int(request.forecast_year),
        "hindcast": True,
        "last_observed_year": int(request.forecast_year - 1),
        "last_observed_fatal_accidents": int(lag_row.fatal_accidents),
        "observed_fatal_accidents": int(actual_row.fatal_accidents),
        "poisson_expected_count": expected,
        "display_rounded_count": int(round(expected)),
        "persistence_baseline": int(lag_row.fatal_accidents),
        "feature_source_document": lag_row.source_document_title,
        "feature_source_status": lag_row.source_status,
        "target_source_document": actual_row.source_document_title,
        "target_source_status": actual_row.source_status,
        "explanation": {
            "method": "Poisson model additive contributions on log expected-count scale",
            "intercept": float(pred.intercept_),
            "feature_contributions": effects,
            "interpretation": "Historical hindcast only. Contributions describe this fitted model, not causes. This is subsidiary-level, not mine-level.",
        },
        "warning": "Exploratory retrospective hindcast on 23 test samples from 2007–2009. Publication-time availability is unverified; this is not a current or operational forecast.",
    }


@app.get("/api/india/source-info")
def source_info():
    return {
        "sources": [
            {"name": "Source-policy eligible fatal-accident target v1", "path": "indian_coal_safety_data/fatal_accident_target_table_v1_20261027/fatal_accident_target_table.csv", "years_used": "1999–2020, with gaps", "level": "CIL subsidiary-year", "use": "Only target input for the active exploratory hindcast"},
            {"name": "DGMS and Ministry of Coal source editions", "path": "indian_coal_safety_data/row_level_source_decisions_20261027/row_level_source_decision_ledger.csv", "years_used": "1999–2025 source observations", "level": "Multiple levels preserved separately", "use": "Provenance and source conflict audit; not loaded as model rows"},
            {"name": "Lok Sabha Question 181 annexure", "url": "https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals", "years_used": "2020–2024", "level": "accident-listed mine/state/year", "use": "separate descriptive mine-level explorer; not model training"},
        ],
        "foreign_mining_data_used_by_this_app": False,
    }
