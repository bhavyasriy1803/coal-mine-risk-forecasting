"""
Coal Mine Safety Risk Forecasting System
FastAPI Backend Application

Serves the REST API for the React dashboard.
"""

import os
import sys
import json
import sqlite3
import logging
import numpy as np
import pandas as pd
import joblib

from dotenv import load_dotenv
load_dotenv()  # Load .env before anything reads os.getenv

from fastapi import FastAPI, HTTPException, Query, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List

from backend.auth import authenticate_user, register_user, require_auth, init_users_table

# Project root (3 levels up from backend/app/main.py)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, PROJECT_ROOT)

DB_PATH = os.path.join(PROJECT_ROOT, 'database', 'coal_mine_safety.db')
MODELS_DIR = os.path.join(PROJECT_ROOT, 'models')

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ===== APP SETUP =====
app = FastAPI(
    title="Coal Mine Safety Risk Forecasting API",
    description="API for mine safety risk prediction, explainability, and analysis",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== MODEL LOADING =====
_models = {}
_scaler = None
_feature_names = None
_thresholds = None


def get_db():
    """Get SQLite connection."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def load_models():
    """Load trained models and preprocessing artifacts."""
    global _models, _scaler, _feature_names, _thresholds
    
    for name in ['logistic_regression', 'random_forest', 'xgboost']:
        path = os.path.join(MODELS_DIR, f'{name}.pkl')
        if os.path.exists(path):
            _models[name] = joblib.load(path)
            logger.info(f"Loaded model: {name}")
    
    _scaler = joblib.load(os.path.join(MODELS_DIR, 'scaler.pkl'))
    _feature_names = joblib.load(os.path.join(MODELS_DIR, 'feature_names.pkl'))
    _thresholds = joblib.load(os.path.join(MODELS_DIR, 'thresholds.pkl'))
    logger.info(f"Loaded {len(_models)} models, {len(_feature_names)} features")


@app.on_event("startup")
async def startup():
    load_models()
    init_users_table()


def _mine_type_onehot(row) -> dict:
    """
    Compute the five mine-type one-hot features that the model was
    trained on.  These were never saved back into featured_mine_year.csv
    so the prediction pipeline needs to reconstruct them from the raw
    categorical columns.
    """
    mt  = str(row.get('mine_type', '') or '').strip()
    cmt = str(row.get('current_mine_type', '') or '').strip()
    return {
        'mine_type_Surface':            1 if mt  == 'Surface'    else 0,
        'mine_type_Underground':        1 if mt  == 'Underground' else 0,
        'mine_type_Unknown':            1 if mt  == 'Unknown'     else 0,
        'current_mine_type_Surface':    1 if cmt == 'Surface'    else 0,
        'current_mine_type_Underground':1 if cmt == 'Underground' else 0,
    }


def _build_feature_vector(row, feature_names: list, onehot: dict) -> list:
    """Build a feature vector from a featured-dataset row, injecting
    mine-type one-hot values that are absent from the saved CSV."""
    vec = []
    for feat in feature_names:
        if feat in onehot:
            vec.append(float(onehot[feat]))
        elif feat in row.index:
            val = row[feat]
            if pd.isna(val) or (isinstance(val, float) and np.isinf(val)):
                val = 0
            vec.append(float(val) if not isinstance(val, str) else 0)
        else:
            vec.append(0)
    return vec


# ===== FORECAST DATA =====
# Every scorable row is keyed by its FORECAST year (CAL_YR = T) and its
# feature columns only contain data from years <= T-1 (`feature_year`).
FEATURED_PATH = os.path.join(PROJECT_ROOT, 'data', 'processed', 'featured_mine_year.csv')
FORECAST_PATH = os.path.join(PROJECT_ROOT, 'data', 'processed', 'forecast_mine_year.csv')


def _load_forecast_frame() -> pd.DataFrame:
    """Historical forecast rows (target year T, data through T-1, with a real
    previous-year record) plus each mine's next-year forecast row
    (last recorded year + 1, outcome unknown)."""
    featured = pd.read_csv(FEATURED_PATH)
    if 'has_prev_year' in featured.columns:
        featured = featured[featured['has_prev_year'] == 1]
    frames = [featured.assign(is_future_forecast=0)]
    if os.path.exists(FORECAST_PATH):
        frames.append(pd.read_csv(FORECAST_PATH).assign(is_future_forecast=1))
    return pd.concat(frames, ignore_index=True)


def _num(row, col, digits=None):
    """Safe numeric getter (NaN/missing -> 0)."""
    val = row.get(col, 0)
    if val is None or pd.isna(val):
        val = 0
    return round(float(val), digits) if digits is not None else int(val)


# ===== PYDANTIC MODELS =====
class PredictionRequest(BaseModel):
    mine_id: int
    model_name: str = "random_forest"


class WhatIfRequest(BaseModel):
    mine_id: int
    cal_yr: int
    changes: dict  # feature_name -> new_value
    model_name: str = "random_forest"


class LoginRequest(BaseModel):
    username: str
    password: str


class RegisterRequest(BaseModel):
    username: str
    email: str
    password: str
    full_name: str = ""


# ===== API ENDPOINTS =====

# ----- Authentication -----
@app.post("/api/auth/login")
async def login(request: LoginRequest):
    """Authenticate user and return a JWT token."""
    token = authenticate_user(request.username, request.password)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid username or password.")
    return {"token": token, "username": request.username}


@app.post("/api/auth/register")
async def register(request: RegisterRequest):
    """Register a new user account and return a JWT token."""
    token = register_user(request.username, request.email, request.password, request.full_name)
    return {"token": token, "username": request.username.strip()}


@app.get("/api/auth/verify")
async def verify_token(user: str = Depends(require_auth)):
    """Verify that the current token is still valid."""
    return {"valid": True, "username": user}


# ----- Dashboard Overview -----
@app.get("/api/dashboard/summary")
async def get_dashboard_summary():
    """Get high-level dashboard summary statistics."""
    conn = get_db()
    try:
        # Total stats
        stats = conn.execute("""
            SELECT 
                COUNT(DISTINCT mine_id) as total_mines,
                COUNT(*) as total_records,
                MIN(cal_yr) as min_year,
                MAX(cal_yr) as max_year,
                SUM(total_accidents) as total_accidents,
                SUM(fatalities) as total_fatalities,
                AVG(accident_rate) as avg_accident_rate
            FROM mine_years
        """).fetchone()
        
        # Risk distribution (latest year)
        latest_year = stats['max_year']
        risk_dist = conn.execute("""
            SELECT risk_label, COUNT(*) as count
            FROM mine_years 
            WHERE cal_yr = ? AND risk_label IS NOT NULL
            GROUP BY risk_label
        """, (latest_year,)).fetchall()
        
        # Year-wise accident trends
        trends = conn.execute("""
            SELECT cal_yr, 
                   SUM(total_accidents) as accidents,
                   SUM(fatalities) as fatalities,
                   COUNT(DISTINCT mine_id) as active_mines,
                   AVG(accident_rate) as avg_rate
            FROM mine_years
            GROUP BY cal_yr
            ORDER BY cal_yr
        """).fetchall()
        
        # Top states
        top_states = conn.execute("""
            SELECT state, 
                   COUNT(DISTINCT mine_id) as mines,
                   SUM(total_accidents) as accidents,
                   SUM(fatalities) as fatalities
            FROM mine_years
            GROUP BY state
            ORDER BY accidents DESC
            LIMIT 10
        """).fetchall()
        
        return {
            "summary": dict(stats),
            "risk_distribution": [dict(r) for r in risk_dist],
            "yearly_trends": [dict(r) for r in trends],
            "top_states": [dict(r) for r in top_states],
        }
    finally:
        conn.close()


# ----- Mine Explorer -----
@app.get("/api/mines")
async def list_mines(
    state: Optional[str] = None,
    mine_type: Optional[str] = None,
    search: Optional[str] = None,
    page: int = 1,
    limit: int = 50,
):
    """List mines with filtering and pagination."""
    conn = get_db()
    try:
        conditions = []
        params = []
        
        if state:
            conditions.append("m.state = ?")
            params.append(state)
        if mine_type:
            conditions.append("m.mine_type = ?")
            params.append(mine_type)
        if search:
            conditions.append("m.mine_name LIKE ?")
            params.append(f"%{search}%")
        
        where = "WHERE " + " AND ".join(conditions) if conditions else ""
        offset = (page - 1) * limit
        
        # Get total count
        count = conn.execute(
            f"SELECT COUNT(*) as cnt FROM mines m {where}", params
        ).fetchone()['cnt']
        
        # Get mines with latest year data
        mines = conn.execute(f"""
            SELECT m.*, 
                   my.cal_yr as latest_year,
                   my.total_accidents as latest_accidents,
                   my.accident_rate as latest_rate,
                   my.risk_label as latest_risk,
                   my.total_employees as latest_employees
            FROM mines m
            LEFT JOIN mine_years my ON m.mine_id = my.mine_id 
                AND my.cal_yr = (SELECT MAX(cal_yr) FROM mine_years WHERE mine_id = m.mine_id)
            {where}
            ORDER BY m.mine_name
            LIMIT ? OFFSET ?
        """, params + [limit, offset]).fetchall()
        
        return {
            "total": count,
            "page": page,
            "limit": limit,
            "mines": [dict(m) for m in mines]
        }
    finally:
        conn.close()


@app.get("/api/mines/{mine_id}")
async def get_mine_detail(mine_id: int):
    """Get detailed mine information with full history."""
    conn = get_db()
    try:
        mine = conn.execute(
            "SELECT * FROM mines WHERE mine_id = ?", (mine_id,)
        ).fetchone()
        
        if not mine:
            raise HTTPException(status_code=404, detail="Mine not found")
        
        history = conn.execute("""
            SELECT * FROM mine_years 
            WHERE mine_id = ? 
            ORDER BY cal_yr
        """, (mine_id,)).fetchall()
        
        return {
            "mine": dict(mine),
            "history": [dict(h) for h in history]
        }
    finally:
        conn.close()


# ----- Risk Prediction -----
@app.get("/api/predict/{mine_id}")
async def predict_risk(mine_id: int, model_name: str = "random_forest"):
    """Forecast next-year risk for a mine: features come from the mine's
    last recorded year (and earlier); the forecast is for the following year."""
    if model_name not in _models:
        raise HTTPException(status_code=400, detail=f"Model '{model_name}' not found")
    
    conn = get_db()
    try:
        # Next-year forecast row for this mine (built from history only)
        featured = pd.read_csv(FORECAST_PATH)
        
        mine_data = featured[featured['MINE_ID'] == mine_id].sort_values('CAL_YR')
        if mine_data.empty:
            raise HTTPException(status_code=404, detail="Mine ID not found in the dataset. No prediction data is available for this mine.")
        
        latest = mine_data.iloc[-1]
        onehot = _mine_type_onehot(latest)
        feature_vector = _build_feature_vector(latest, _feature_names, onehot)
        
        X = np.array(feature_vector).reshape(1, -1)
        X_scaled = _scaler.transform(X)
        
        # Predict
        model = _models[model_name]
        prediction = model.predict(X_scaled)[0]
        probabilities = model.predict_proba(X_scaled)[0]
        
        label_map = {0: 'Low', 1: 'Medium', 2: 'High'}
        
        return {
            "mine_id": mine_id,
            "mine_name": str(latest.get('mine_name', 'Unknown')),
            "latest_year": int(latest['feature_year']),      # kept for compatibility
            "last_data_year": int(latest['feature_year']),
            "forecast_year": int(latest['CAL_YR']),
            "model_name": model_name,
            "predicted_risk": label_map.get(int(prediction), str(prediction)),
            "probabilities": {
                "Low": round(float(probabilities[0]), 4),
                "Medium": round(float(probabilities[1]), 4),
                "High": round(float(probabilities[2]), 4),
            },
            "key_stats": {
                # Actual values from the last historical data year
                "total_employee_hours": _num(latest, 'lag1_total_employee_hours'),
                "total_accidents": _num(latest, 'lag1_total_accidents'),
                "accident_rate": _num(latest, 'lag1_accident_rate', 2),
                "total_violations": _num(latest, 'lag1_total_violations'),
            }
        }
    finally:
        conn.close()


# ----- SHAP Explainability -----
@app.get("/api/shap/global")
async def get_global_shap(model_name: str = "random_forest", top_n: int = 20):
    """Get global SHAP feature importance."""
    shap_path = os.path.join(MODELS_DIR, 'shap', 'global_feature_importance.csv')
    
    if os.path.exists(shap_path):
        df = pd.read_csv(shap_path)
        return {
            "model_name": model_name,
            "features": df.head(top_n).to_dict('records'),
            "disclaimer": "SHAP values indicate feature contributions to the model's prediction, not causal effects."
        }
    
    # Compute on the fly
    try:
        from ml.explainability.shap_explainer import get_shap_explainer, compute_shap_values, get_global_feature_importance, save_shap_results
        
        featured = pd.read_csv(os.path.join(PROJECT_ROOT, 'data', 'processed', 'featured_mine_year.csv'))
        
        # Use a sample for speed
        sample = featured.sample(min(500, len(featured)), random_state=42)
        X_sample = []
        for _, row in sample.iterrows():
            vec = []
            for feat in _feature_names:
                val = row.get(feat, 0)
                if pd.isna(val) or (isinstance(val, float) and np.isinf(val)):
                    val = 0
                vec.append(float(val) if not isinstance(val, str) else 0)
            X_sample.append(vec)
        X_sample = np.array(X_sample)
        X_scaled = _scaler.transform(X_sample)
        
        model = _models[model_name]
        explainer = get_shap_explainer(model, X_scaled, model_name)
        shap_values = compute_shap_values(explainer, X_scaled, model_name)
        importance = get_global_feature_importance(shap_values, _feature_names, class_idx=2)
        save_shap_results(importance)
        
        return {
            "model_name": model_name,
            "features": importance.head(top_n).to_dict('records'),
            "disclaimer": "SHAP values indicate feature contributions to the model's prediction, not causal effects."
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"SHAP computation error: {str(e)}")


@app.get("/api/shap/local/{mine_id}")
async def get_local_shap(mine_id: int, model_name: str = "random_forest"):
    """Get SHAP explanation for a specific mine's prediction."""
    if model_name not in _models:
        raise HTTPException(status_code=400, detail=f"Model not found: {model_name}")
    
    try:
        from ml.explainability.shap_explainer import get_shap_explainer, explain_single_prediction
        
        featured = pd.read_csv(FORECAST_PATH)   # same next-year forecast row as /api/predict
        mine_data = featured[featured['MINE_ID'] == mine_id].sort_values('CAL_YR')
        
        if mine_data.empty:
            raise HTTPException(status_code=404, detail="Mine not found")
        
        latest = mine_data.iloc[-1]
        onehot = _mine_type_onehot(latest)
        feature_vector = _build_feature_vector(latest, _feature_names, onehot)
        
        X = np.array(feature_vector).reshape(1, -1)
        X_scaled = _scaler.transform(X)
        
        model = _models[model_name]
        prediction = int(model.predict(X_scaled)[0])
        proba = model.predict_proba(X_scaled)[0]
        
        explainer = get_shap_explainer(model, X_scaled, model_name)
        
        explanation = explain_single_prediction(
            explainer, X_scaled[0], _feature_names,
            prediction, proba
        )
        
        return {
            "mine_id": mine_id,
            "mine_name": str(latest.get('mine_name', 'Unknown')),
            "year": int(latest['CAL_YR']),
            "forecast_year": int(latest['CAL_YR']),
            "last_data_year": int(latest['feature_year']),
            "explanation": explanation
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/whatif/years/{mine_id}")
async def get_whatif_years(mine_id: int):
    """Return FORECAST years available for this mine (newest first). Forecast
    year T always uses data through T-1; the newest is the next-year forecast."""
    try:
        featured = _load_forecast_frame()
        mine_data = featured[featured['MINE_ID'] == mine_id]
        if mine_data.empty:
            raise HTTPException(status_code=404, detail="Mine ID not found in the dataset.")
        years = sorted(mine_data['CAL_YR'].unique().tolist(), reverse=True)
        return {"mine_id": mine_id, "years": [int(y) for y in years],
                "year_meaning": "forecast_year (features from forecast_year - 1)"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/whatif/features/{mine_id}")
async def get_whatif_features(mine_id: int, cal_yr: Optional[int] = None):
    """Return feature values for a specific mine-year.
    Returns 404 when the requested year does not exist for this mine — no silent fallback.
    cal_yr is the FORECAST year; features come from cal_yr - 1 and earlier."""
    try:
        featured = _load_forecast_frame()
        mine_data = featured[featured['MINE_ID'] == mine_id].sort_values('CAL_YR')

        if mine_data.empty:
            raise HTTPException(status_code=404, detail="Mine ID not found in the dataset. No data available for this mine.")

        if cal_yr:
            row_df = mine_data[mine_data['CAL_YR'] == cal_yr]
            if row_df.empty:
                available = sorted(mine_data['CAL_YR'].unique().tolist())
                raise HTTPException(
                    status_code=404,
                    detail=f"Year {cal_yr} is not in the dataset for mine {mine_id}. Available years: {available}"
                )
            row = row_df.iloc[0]
        else:
            row = mine_data.iloc[-1]

        onehot = _mine_type_onehot(row)
        feature_vector = _build_feature_vector(row, _feature_names, onehot)
        features = {name: val for name, val in zip(_feature_names, feature_vector)}

        return {
            "mine_id": mine_id,
            "cal_yr": int(row['CAL_YR']),
            "forecast_year": int(row['CAL_YR']),
            "last_data_year": int(row['CAL_YR']) - 1,
            "mine_name": str(row.get('mine_name', 'Unknown')),
            "features": features,
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ----- Risk Trends -----
@app.get("/api/trends/yearly")
async def get_yearly_trends():
    """Get year-wise accident and safety trends."""
    conn = get_db()
    try:
        trends = conn.execute("""
            SELECT cal_yr,
                   COUNT(DISTINCT mine_id) as active_mines,
                   SUM(total_accidents) as total_accidents,
                   SUM(fatalities) as fatalities,
                   SUM(total_employee_hours) as total_hours,
                   AVG(accident_rate) as avg_accident_rate,
                   SUM(total_violations) as total_violations,
                   SUM(ss_violations) as ss_violations,
                   SUM(CASE WHEN risk_label = 'High' THEN 1 ELSE 0 END) as high_risk_mines,
                   SUM(CASE WHEN risk_label = 'Low' THEN 1 ELSE 0 END) as low_risk_mines
            FROM mine_years
            GROUP BY cal_yr
            ORDER BY cal_yr
        """).fetchall()
        
        return {"trends": [dict(t) for t in trends]}
    finally:
        conn.close()


@app.get("/api/trends/mine/{mine_id}")
async def get_mine_trends(mine_id: int):
    """Get year-wise trends for a specific mine."""
    conn = get_db()
    try:
        history = conn.execute("""
            SELECT cal_yr, total_accidents, fatalities, 
                   total_employee_hours, accident_rate,
                   total_violations, ss_violations,
                   total_inspections, risk_label,
                   total_employees, coal_production,
                   days_lost
            FROM mine_years
            WHERE mine_id = ?
            ORDER BY cal_yr
        """, (mine_id,)).fetchall()
        
        if not history:
            raise HTTPException(status_code=404, detail="Mine not found")
        
        mine = conn.execute(
            "SELECT * FROM mines WHERE mine_id = ?", (mine_id,)
        ).fetchone()
        
        return {
            "mine": dict(mine) if mine else {},
            "history": [dict(h) for h in history]
        }
    finally:
        conn.close()


# ----- Hazard Analysis -----
@app.get("/api/hazards")
async def get_hazard_analysis(year: Optional[int] = None, mine_id: Optional[int] = None):
    """Get hazard category breakdown, optionally filtered by mine and/or year."""
    conn = get_db()
    try:
        conditions = []
        if year:
            conditions.append(f"cal_yr = {year}")
        if mine_id:
            conditions.append(f"mine_id = {mine_id}")
        where = ("WHERE " + " AND ".join(conditions)) if conditions else ""
        
        result = conn.execute(f"""
            SELECT 
                SUM(hazard_ground_roof_failure) as ground_roof_failure,
                SUM(hazard_machinery_transport) as machinery_transport,
                SUM(hazard_slip_fall) as slip_fall,
                SUM(hazard_handling_materials) as handling_materials,
                SUM(hazard_electrical) as electrical,
                SUM(hazard_explosion_gas_fire) as explosion_gas_fire,
                SUM(hazard_handtools) as handtools,
                SUM(hazard_water_flooding) as water_flooding,
                SUM(hazard_other) as other
            FROM mine_years
            {where}
        """).fetchone()
        
        hazards = dict(result)
        total = sum(v for v in hazards.values() if v)
        
        return {
            "year": year or "all",
            "hazards": hazards,
            "total": total,
            "percentages": {k: round(v/total*100, 1) if total > 0 else 0 
                           for k, v in hazards.items()}
        }
    finally:
        conn.close()


@app.get("/api/hazards/trends")
async def get_hazard_trends():
    """Get hazard category trends over time."""
    conn = get_db()
    try:
        trends = conn.execute("""
            SELECT cal_yr,
                   SUM(hazard_ground_roof_failure) as ground_roof_failure,
                   SUM(hazard_machinery_transport) as machinery_transport,
                   SUM(hazard_slip_fall) as slip_fall,
                   SUM(hazard_handling_materials) as handling_materials,
                   SUM(hazard_electrical) as electrical,
                   SUM(hazard_explosion_gas_fire) as explosion_gas_fire,
                   SUM(hazard_handtools) as handtools,
                   SUM(hazard_water_flooding) as water_flooding,
                   SUM(hazard_other) as other
            FROM mine_years
            GROUP BY cal_yr
            ORDER BY cal_yr
        """).fetchall()
        
        return {"trends": [dict(t) for t in trends]}
    finally:
        conn.close()


# ----- What-If Analysis -----
@app.post("/api/whatif")
async def run_whatif(request: WhatIfRequest):
    """Run a what-if scenario analysis."""
    if request.model_name not in _models:
        raise HTTPException(status_code=400, detail=f"Model not found: {request.model_name}")
    
    try:
        featured = _load_forecast_frame()   # cal_yr = forecast year
        if request.cal_yr:
            mine_data = featured[
                (featured['MINE_ID'] == request.mine_id) & 
                (featured['CAL_YR'] == request.cal_yr)
            ]
            if mine_data.empty:
                mine_all = featured[featured['MINE_ID'] == request.mine_id]
                if mine_all.empty:
                    raise HTTPException(status_code=404, detail="Mine not found in dataset")
                available = sorted(mine_all['CAL_YR'].unique().tolist())
                raise HTTPException(
                    status_code=404,
                    detail=f"Year {request.cal_yr} is not in the dataset for mine {request.mine_id}. Available years: {available}"
                )
        else:
            mine_all = featured[featured['MINE_ID'] == request.mine_id].sort_values('CAL_YR')
            if mine_all.empty:
                raise HTTPException(status_code=404, detail="Mine not found in dataset")
            mine_data = mine_all.iloc[[-1]]
        
        row = mine_data.iloc[0]
        onehot = _mine_type_onehot(row)
        feature_vector = _build_feature_vector(row, _feature_names, onehot)
        baseline = {name: val for name, val in zip(_feature_names, feature_vector)}
        
        from ml.prediction.whatif_engine import run_whatif_scenario
        
        result = run_whatif_scenario(
            baseline_features=baseline,
            scenario_changes=request.changes,
            model=_models[request.model_name],
            scaler=_scaler,
            feature_names=_feature_names
        )
        
        result['mine_id'] = request.mine_id
        result['cal_yr'] = int(row['CAL_YR'])
        result['forecast_year'] = int(row['CAL_YR'])
        result['last_data_year'] = int(row['CAL_YR']) - 1
        result['disclaimer'] = ("Hypothetical model-based scenario. Shows how the forecast responds "
                                "to changed inputs; it is not a causal effect or a guarantee.")
        result['model_name'] = request.model_name
        
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ----- Model Performance -----
@app.get("/api/models/performance")
async def get_model_performance():
    """Get model comparison metrics."""
    conn = get_db()
    try:
        metrics = conn.execute("""
            SELECT model_name, metric_name, metric_value
            FROM model_metrics
            ORDER BY model_name, metric_name
        """).fetchall()
        
        # Group by model
        models = {}
        for m in metrics:
            name = m['model_name']
            if name not in models:
                models[name] = {}
            models[name][m['metric_name']] = round(m['metric_value'], 4)
        
        # Also load confusion matrices from JSON
        eval_dir = os.path.join(MODELS_DIR, 'evaluation')
        for model_name in models:
            json_path = os.path.join(eval_dir, f'{model_name}_metrics.json')
            if os.path.exists(json_path):
                with open(json_path) as f:
                    full_metrics = json.load(f)
                if 'confusion_matrix' in full_metrics:
                    models[model_name]['confusion_matrix'] = full_metrics['confusion_matrix']
        
        return {"models": models}
    finally:
        conn.close()


@app.get("/api/models/available")
async def list_available_models():
    """List available trained models."""
    return {
        "models": list(_models.keys()),
        "default": "random_forest",
        "feature_count": len(_feature_names) if _feature_names else 0,
        "thresholds": _thresholds
    }


# ----- Utility -----
@app.get("/api/filters")
async def get_filter_options():
    """Get available filter options for dropdowns."""
    conn = get_db()
    try:
        states = conn.execute(
            "SELECT DISTINCT state FROM mines WHERE state IS NOT NULL ORDER BY state"
        ).fetchall()
        
        mine_types = conn.execute(
            "SELECT DISTINCT mine_type FROM mine_years WHERE mine_type IS NOT NULL ORDER BY mine_type"
        ).fetchall()
        
        years = conn.execute(
            "SELECT DISTINCT cal_yr FROM mine_years ORDER BY cal_yr"
        ).fetchall()
        
        return {
            "states": [r['state'] for r in states],
            "mine_types": [r['mine_type'] for r in mine_types],
            "years": [r['cal_yr'] for r in years]
        }
    finally:
        conn.close()


# ===== HEALTH CHECK =====
@app.get("/api/health")
async def health_check():
    return {
        "status": "healthy",
        "models_loaded": list(_models.keys()),
        "database": os.path.exists(DB_PATH)
    }
