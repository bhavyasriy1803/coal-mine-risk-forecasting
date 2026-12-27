"""
Coal Mine Safety Risk Forecasting System
What-If Scenario Engine

Allows users to modify selected input conditions and observe
how the model's predicted risk changes.

IMPORTANT: What-if results are model-based hypothetical scenarios.
They do NOT prove causality or guarantee prevention.
"""

import numpy as np
import pandas as pd
import joblib
import os
import logging

logger = logging.getLogger(__name__)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODELS_DIR = os.path.join(PROJECT_ROOT, 'models')

LABEL_MAP = {0: 'Low', 1: 'Medium', 2: 'High'}


def load_model_artifacts():
    """Load trained model, scaler, feature names, and thresholds."""
    model = joblib.load(os.path.join(MODELS_DIR, 'random_forest.pkl'))
    scaler = joblib.load(os.path.join(MODELS_DIR, 'scaler.pkl'))
    feature_names = joblib.load(os.path.join(MODELS_DIR, 'feature_names.pkl'))
    thresholds = joblib.load(os.path.join(MODELS_DIR, 'thresholds.pkl'))
    return model, scaler, feature_names, thresholds


def get_feature_ranges(featured_df: pd.DataFrame, feature_names: list) -> dict:
    """
    Get valid ranges for features based on training data.
    Used to validate what-if scenario inputs.
    """
    ranges = {}
    for feat in feature_names:
        if feat in featured_df.columns and pd.api.types.is_numeric_dtype(featured_df[feat]):
            ranges[feat] = {
                'min': float(featured_df[feat].min()),
                'max': float(featured_df[feat].max()),
                'mean': float(featured_df[feat].mean()),
                'median': float(featured_df[feat].median()),
            }
    return ranges


def run_whatif_scenario(
    baseline_features: dict,
    scenario_changes: dict,
    model=None,
    scaler=None,
    feature_names: list = None,
) -> dict:
    """
    Run a what-if scenario comparison.
    
    PSEUDOCODE:
    1. Create baseline feature vector from mine's current data
    2. Apply scenario changes to create modified feature vector
    3. Scale both using the fitted scaler
    4. Predict risk for both baseline and scenario
    5. Compare predictions
    6. Return comparison result with disclaimer
    
    Args:
        baseline_features: dict of feature_name -> value for the baseline
        scenario_changes: dict of feature_name -> new_value for the scenario
        model: trained model (if None, loads default)
        scaler: fitted scaler
        feature_names: list of feature names in model order
    
    Returns:
        Dict with baseline prediction, scenario prediction, comparison
    """
    if model is None or scaler is None or feature_names is None:
        model, scaler, feature_names, _ = load_model_artifacts()
    
    # Build baseline vector
    baseline_vector = np.zeros(len(feature_names))
    for i, feat in enumerate(feature_names):
        if feat in baseline_features:
            baseline_vector[i] = baseline_features[feat]
    
    # Build scenario vector (copy baseline, then apply changes)
    scenario_vector = baseline_vector.copy()
    changed_features = []
    for feat, new_val in scenario_changes.items():
        if feat in feature_names:
            idx = feature_names.index(feat)
            old_val = baseline_vector[idx]
            scenario_vector[idx] = new_val
            changed_features.append({
                'feature': feat,
                'baseline_value': float(old_val),
                'scenario_value': float(new_val),
            })
    
    # Scale
    baseline_scaled = scaler.transform(baseline_vector.reshape(1, -1))
    scenario_scaled = scaler.transform(scenario_vector.reshape(1, -1))
    
    # Predict
    baseline_pred = model.predict(baseline_scaled)[0]
    scenario_pred = model.predict(scenario_scaled)[0]
    baseline_proba = model.predict_proba(baseline_scaled)[0]
    scenario_proba = model.predict_proba(scenario_scaled)[0]
    
    result = {
        'baseline': {
            'predicted_risk': LABEL_MAP.get(int(baseline_pred), str(baseline_pred)),
            'probabilities': {
                LABEL_MAP[i]: round(float(p), 4) for i, p in enumerate(baseline_proba)
            }
        },
        'scenario': {
            'predicted_risk': LABEL_MAP.get(int(scenario_pred), str(scenario_pred)),
            'probabilities': {
                LABEL_MAP[i]: round(float(p), 4) for i, p in enumerate(scenario_proba)
            }
        },
        'changed_features': changed_features,
        'risk_changed': LABEL_MAP.get(int(baseline_pred)) != LABEL_MAP.get(int(scenario_pred)),
        'disclaimer': (
            "This is a model-based hypothetical scenario. "
            "Changing input conditions in the model does not guarantee "
            "the same outcome in the real world. The model's prediction "
            "is based on historical patterns and should not be interpreted "
            "as a causal relationship."
        )
    }
    
    return result
