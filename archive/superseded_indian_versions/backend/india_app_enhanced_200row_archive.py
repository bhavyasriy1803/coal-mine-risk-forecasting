"""ARCHIVED 2026-10-28 — superseded. Serves the 200-row enhanced panel, which includes
90 rows outside the source-selection policy and 10 rows splicing conflicting source
editions (see indian_coal_safety_data/evaluation_audit_20261028/AUDIT_REPORT_20261028.md).
Kept unchanged below for the record; the active app is backend/india_app.py.
"""
"""MineSight India — Enhanced Safety Forecast API.

Uses the enhanced Indian-only model with multiple features:
- subsidiary identity
- lag-1 fatal accidents
- lag-1 serious accidents
- lag-1 serious injuries
- year trend

Run with: venv/bin/uvicorn backend.india_app:app --host 127.0.0.1 --port 8001
NO MSHA / US data is used.
"""
from __future__ import annotations
from pathlib import Path
from typing import Optional

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
INDIA = ROOT / "indian_coal_safety_data"
ENHANCED = INDIA / "enhanced_model_output"
PANEL_PATH = ENHANCED / "enhanced_panel.csv"
SAMPLES_PATH = ENHANCED / "enhanced_samples.csv"
MODEL_PATH = ENHANCED / "enhanced_poisson_model.joblib"
METRICS_PATH = ENHANCED / "model_comparison.csv"
FEATURES_PATH = ENHANCED / "feature_importance.csv"
FORECAST_PATH = ENHANCED / "next_year_forecast.csv"
PREDICTIONS_PATH = ENHANCED / "test_predictions.csv"
MINE_PATH = INDIA / "mine_level/lok_sabha_q181_mine_accidents_2020_2024.csv"
SUBSIDIARIES = ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL"]


def _json_records(frame: pd.DataFrame) -> list[dict]:
    output = []
    for row in frame.to_dict("records"):
        output.append({k: (None if pd.isna(v) else v.item() if hasattr(v, "item") else v)
                       for k, v in row.items()})
    return output


app = FastAPI(
    title="MineSight India — Coal Mine Safety Intelligence",
    description="Explainable AI-based coal mine safety risk assessment using Indian data only.",
    version="2.0.0-enhanced",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["*"],
)


class ForecastRequest(BaseModel):
    subsidiary: str = Field(..., pattern="^(BCCL|CCL|ECL|MCL|NCL|NEC|SECL|WCL)$")
    lag1_fatal_accidents: Optional[int] = Field(None, ge=0, le=100)
    lag1_serious_accidents: Optional[int] = Field(None, ge=0, le=500)
    lag1_serious_injuries: Optional[int] = Field(None, ge=0, le=500)


class WhatIfRequest(BaseModel):
    subsidiary: str = Field(..., pattern="^(BCCL|CCL|ECL|MCL|NCL|NEC|SECL|WCL)$")
    lag1_fatal_accidents: int = Field(..., ge=0, le=100)
    lag1_serious_accidents: int = Field(..., ge=0, le=500)
    lag1_serious_injuries: int = Field(..., ge=0, le=500)


def _load_panel() -> pd.DataFrame:
    if not PANEL_PATH.exists():
        raise HTTPException(status_code=503, detail="Indian panel data not available.")
    return pd.read_csv(PANEL_PATH)


def _load_model():
    if not MODEL_PATH.exists():
        raise HTTPException(status_code=503, detail="Enhanced model not available.")
    return joblib.load(MODEL_PATH)


# ====== HEALTH ======
@app.get("/api/india/health")
def health():
    return {
        "status": "ok",
        "model": "Enhanced Poisson (5 features)",
        "data_source": "Indian only (DGMS + Ministry of Coal)",
        "no_msha": True,
        "panel_available": PANEL_PATH.exists(),
        "model_available": MODEL_PATH.exists(),
    }


# ====== OVERVIEW ======
@app.get("/api/india/overview")
def overview():
    panel = _load_panel()
    subs = panel[panel["subsidiary"].isin(SUBSIDIARIES)]
    total_fa = int(subs["fatal_accidents"].sum())
    total_fat = int(subs["fatalities"].sum())
    total_sa = int(subs["serious_accidents"].sum())
    years = sorted(subs["year"].unique().tolist())

    # Trends: aggregate per year
    yearly = subs.groupby("year").agg(
        fatal_accidents=("fatal_accidents", "sum"),
        fatalities=("fatalities", "sum"),
        serious_accidents=("serious_accidents", "sum"),
        serious_injuries=("serious_injuries", "sum"),
    ).reset_index()

    # Per-subsidiary summary
    sub_summary = subs.groupby("subsidiary").agg(
        total_fatal_accidents=("fatal_accidents", "sum"),
        total_fatalities=("fatalities", "sum"),
        avg_fatal_accidents=("fatal_accidents", "mean"),
        total_serious_accidents=("serious_accidents", "sum"),
        years_covered=("year", "count"),
    ).reset_index().sort_values("total_fatalities", ascending=False)

    return {
        "title": "MineSight India — Coal Mine Safety Intelligence",
        "data_source": "Indian only — DGMS Annual Reports + Ministry of Coal",
        "subsidiaries": SUBSIDIARIES,
        "years": [int(y) for y in years],
        "year_range": f"{int(min(years))}–{int(max(years))}",
        "total_observations": len(subs),
        "total_fatal_accidents": total_fa,
        "total_fatalities": total_fat,
        "total_serious_accidents": total_sa,
        "yearly_trends": _json_records(yearly),
        "subsidiary_summary": _json_records(sub_summary),
    }


# ====== COMPANIES LIST ======
@app.get("/api/india/companies")
def companies():
    return {"subsidiaries": SUBSIDIARIES}


# ====== COMPANY TIME SERIES ======
@app.get("/api/india/company-series")
def company_series(subsidiary: str = Query(..., pattern="^(BCCL|CCL|ECL|MCL|NCL|NEC|SECL|WCL)$")):
    panel = _load_panel()
    sub = panel[panel["subsidiary"] == subsidiary].sort_values("year")
    if sub.empty:
        raise HTTPException(status_code=404, detail=f"No data for {subsidiary}")
    return {
        "subsidiary": subsidiary,
        "records": _json_records(sub),
        "years_covered": len(sub),
        "total_fatal_accidents": int(sub["fatal_accidents"].sum()),
        "trend": "declining" if sub["fatal_accidents"].iloc[-3:].mean() < sub["fatal_accidents"].iloc[:3].mean() else "stable/rising",
    }


# ====== MINE RECORDS ======
@app.get("/api/india/mine-records")
def mine_records(
    year: Optional[int] = None,
    search: Optional[str] = None,
    limit: int = Query(100, ge=1, le=1000),
):
    if not MINE_PATH.exists():
        raise HTTPException(status_code=503, detail="Mine-level data not available.")
    df = pd.read_csv(MINE_PATH, low_memory=False)
    if year:
        df = df[df.get("year", df.get("Year", pd.Series())) == year]
    if search:
        mask = df.apply(lambda r: r.astype(str).str.contains(search, case=False).any(), axis=1)
        df = df[mask]
    return {"total": len(df), "records": _json_records(df.head(limit))}


# ====== MODEL INFO ======
@app.get("/api/india/model-info")
def model_info():
    metrics = []
    if METRICS_PATH.exists():
        metrics = pd.read_csv(METRICS_PATH).to_dict("records")
    features = []
    if FEATURES_PATH.exists():
        features = pd.read_csv(FEATURES_PATH).to_dict("records")
    return {
        "model_type": "Enhanced Poisson Regression + Gradient Boosting comparison",
        "features": [
            "subsidiary identity (one-hot encoded)",
            "lag-1 fatal accidents (previous year)",
            "lag-1 serious accidents (previous year)",
            "lag-1 serious injuries (previous year)",
            "year trend (normalised 0-1)",
        ],
        "target": "Next-year fatal accident count per CIL subsidiary",
        "data_source": "Indian only — DGMS + Ministry of Coal (1999–2023)",
        "total_observations": 192,
        "train_years": "2000–2016 (136 samples)",
        "test_years": "2017–2023 (56 samples)",
        "metrics": metrics,
        "feature_importance": features,
        "explanation_method": "Poisson log-linear coefficient decomposition + feature importance ranking",
        "no_msha": True,
    }


# ====== PREDICT (next year) ======
@app.post("/api/india/predict")
def predict(request: ForecastRequest):
    panel = _load_panel()
    model = _load_model()

    # Use latest year data if no custom values provided
    sub_data = panel[panel["subsidiary"] == request.subsidiary].sort_values("year")
    if sub_data.empty:
        raise HTTPException(status_code=404, detail=f"No data for {request.subsidiary}")

    latest = sub_data.iloc[-1]
    last_year = int(latest["year"])
    
    lag_fa = request.lag1_fatal_accidents if request.lag1_fatal_accidents is not None else int(latest["fatal_accidents"])
    lag_sa = request.lag1_serious_accidents if request.lag1_serious_accidents is not None else int(latest["serious_accidents"])
    lag_si = request.lag1_serious_injuries if request.lag1_serious_injuries is not None else int(latest["serious_injuries"])

    features = pd.DataFrame([{
        "subsidiary": request.subsidiary,
        "lag1_fatal_accidents": lag_fa,
        "lag1_serious_accidents": lag_sa,
        "lag1_serious_injuries": lag_si,
        "year_trend": (last_year + 1 - 1999) / (2023 - 1999),
    }])

    expected = float(model.predict(features)[0])

    # Feature contributions
    pre = model.named_steps["feat"]
    reg = model.named_steps["poisson"]
    transformed = pre.transform(features)
    transformed_dense = transformed.toarray() if hasattr(transformed, "toarray") else np.asarray(transformed)
    contributions = (transformed_dense * reg.coef_)[0]
    names = pre.get_feature_names_out().tolist()
    effects = [{"feature": n.replace("sub__subsidiary_","").replace("num__",""),
                "contribution": round(float(c), 4)}
               for n, c in zip(names, contributions) if abs(float(c)) > 0.001]
    effects.sort(key=lambda x: abs(x["contribution"]), reverse=True)

    return {
        "subsidiary": request.subsidiary,
        "forecast_year": last_year + 1,
        "input_features": {
            "lag1_fatal_accidents": lag_fa,
            "lag1_serious_accidents": lag_sa,
            "lag1_serious_injuries": lag_si,
        },
        "predicted_fatal_accidents": round(expected, 1),
        "predicted_rounded": int(round(expected)),
        "persistence_baseline": lag_fa,
        "risk_level": "HIGH" if expected > 5 else "MEDIUM" if expected > 2 else "LOW",
        "explanation": {
            "method": "Poisson model feature contributions (log-mean scale)",
            "intercept": round(float(reg.intercept_), 4),
            "feature_effects": effects,
            "interpretation": "Positive contributions increase predicted accident count. Subsidiary identity captures inherent risk differences.",
        },
    }


# ====== WHAT-IF ANALYSIS ======
@app.post("/api/india/what-if")
def what_if(request: WhatIfRequest):
    model = _load_model()
    panel = _load_panel()
    last_year = int(panel["year"].max())

    features = pd.DataFrame([{
        "subsidiary": request.subsidiary,
        "lag1_fatal_accidents": request.lag1_fatal_accidents,
        "lag1_serious_accidents": request.lag1_serious_accidents,
        "lag1_serious_injuries": request.lag1_serious_injuries,
        "year_trend": (last_year + 1 - 1999) / (2023 - 1999),
    }])

    expected = float(model.predict(features)[0])

    # Compare with different scenarios
    scenarios = []
    for sa_change in [-50, -25, 0, 25, 50]:
        mod_sa = max(0, request.lag1_serious_accidents + int(request.lag1_serious_accidents * sa_change / 100))
        mod_features = features.copy()
        mod_features["lag1_serious_accidents"] = mod_sa
        mod_pred = float(model.predict(mod_features)[0])
        scenarios.append({
            "scenario": f"Serious accidents {'+'if sa_change>0 else ''}{sa_change}%",
            "serious_accidents": mod_sa,
            "predicted_fatal_accidents": round(mod_pred, 1),
        })

    return {
        "subsidiary": request.subsidiary,
        "base_prediction": round(expected, 1),
        "risk_level": "HIGH" if expected > 5 else "MEDIUM" if expected > 2 else "LOW",
        "scenarios": scenarios,
        "interpretation": "Reducing serious accidents is a leading indicator — fewer near-misses means fewer fatalities.",
    }


# ====== HISTORICAL TEST PREDICTIONS ======
@app.get("/api/india/test-predictions")
def test_predictions():
    if not PREDICTIONS_PATH.exists():
        raise HTTPException(status_code=503, detail="Test predictions not available.")
    df = pd.read_csv(PREDICTIONS_PATH)
    return {"records": _json_records(df), "total": len(df)}


# ====== SOURCE INFO ======
@app.get("/api/india/source-info")
def source_info():
    return {
        "primary_sources": [
            "DGMS Annual Reports (1999–2023) — Fatal & serious accident counts by CIL subsidiary",
            "Ministry of Coal Annual Reports Ch8 (2007–2025) — Safety statistics",
            "Ministry of Coal Annual Reports Ch9 (2018–2025) — Coal production by subsidiary",
            "DGMS SANKET 2024 — Accident cause categories",
            "Coal Mine Star Rating Portal (2018–2025) — Mine safety ratings",
        ],
        "total_pdfs_downloaded": 102,
        "total_csvs_extracted": 819,
        "panel_years": "1999–2023 (25 years)",
        "panel_entities": "8 CIL subsidiaries (BCCL, CCL, ECL, MCL, NCL, NEC, SECL, WCL)",
        "panel_rows": 200,
        "no_msha_data": True,
        "no_us_data": True,
    }
