"""
Coal Mine Safety Risk Forecasting System
SHAP Explainability Module

Uses SHAP (SHapley Additive exPlanations) to explain model predictions.

Important Notes:
    - SHAP shows how features contributed to the MODEL'S prediction
    - SHAP does NOT prove real-world causal relationships
    - Use language like "X contributed to the model's prediction"
    - Never say "SHAP proves X causes accidents"
"""

import numpy as np
import pandas as pd
import shap
import os
import joblib
import logging
import json

logger = logging.getLogger(__name__)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODELS_DIR = os.path.join(PROJECT_ROOT, 'models')

def get_shap_explainer(model, X_train_sample, model_name: str):
    """Select TreeExplainer for RF/XGBoost, LinearExplainer for logistic regression."""
    logger.info(f"Creating SHAP explainer for {model_name}...")
    
    if model_name in ['random_forest', 'xgboost']:
        explainer = shap.TreeExplainer(model)
    elif model_name == 'logistic_regression':
        explainer = shap.LinearExplainer(model, X_train_sample)
    else:
        # Fallback for unknown model types
        explainer = shap.KernelExplainer(model.predict_proba, X_train_sample[:100])
    
    return explainer

def compute_shap_values(explainer, X, model_name: str):
    """Compute SHAP values for the given feature matrix."""
    logger.info(f"Computing SHAP values for {len(X)} samples...")
    
    shap_values = explainer.shap_values(X)
    
    # Handle different SHAP output formats
    if isinstance(shap_values, list):
        # Multiclass: list of arrays, one per class
        logger.info(f"  SHAP values: {len(shap_values)} classes, shape {shap_values[0].shape}")
    elif isinstance(shap_values, np.ndarray):
        if shap_values.ndim == 3:
            logger.info(f"  SHAP values shape: {shap_values.shape}")
        else:
            logger.info(f"  SHAP values shape: {shap_values.shape}")
    
    return shap_values

def get_global_feature_importance(shap_values, feature_names: list, class_idx: int = 2) -> pd.DataFrame:
    """
    Get global feature importance from SHAP values.
    
    For safety, we focus on class_idx=2 (High Risk) to understand
    what drives high-risk predictions.
    
    PSEUDOCODE:
    1. Extract SHAP values for target class
    2. Compute mean absolute SHAP value per feature
    3. Sort by importance (descending)
    4. Return DataFrame with feature names and importance scores
    """
    # Extract values for the class of interest
    if isinstance(shap_values, list):
        values = shap_values[class_idx]
    elif isinstance(shap_values, np.ndarray) and shap_values.ndim == 3:
        values = shap_values[:, :, class_idx]
    else:
        values = shap_values
    
    # Mean absolute SHAP value per feature
    importance = np.abs(values).mean(axis=0)
    
    result = pd.DataFrame({
        'feature': feature_names,
        'importance': importance
    }).sort_values('importance', ascending=False).reset_index(drop=True)
    
    logger.info("Global Feature Importance (Top 15):")
    for _, row in result.head(15).iterrows():
        logger.info(f"  {row['feature']:40s} {row['importance']:.4f}")
    
    return result

def explain_single_prediction(
    explainer, 
    X_single, 
    feature_names: list,
    prediction: int,
    prediction_proba: list,
    class_idx: int = None
) -> dict:
    """
    Explain a single prediction using SHAP.
    
    PSEUDOCODE:
    1. Compute SHAP values for single instance
    2. Extract values for predicted class
    3. Identify top positive and negative contributors
    4. Create explanation dictionary
    5. Return explanation
    """
    if class_idx is None:
        class_idx = prediction
    
    # Ensure X_single is 2D
    if X_single.ndim == 1:
        X_single = X_single.reshape(1, -1)
    
    shap_values = explainer.shap_values(X_single)
    
    # Extract for predicted class
    if isinstance(shap_values, list):
        values = shap_values[class_idx][0]
    elif isinstance(shap_values, np.ndarray) and shap_values.ndim == 3:
        values = shap_values[0, :, class_idx]
    else:
        values = shap_values[0] if shap_values.ndim > 1 else shap_values
    
    # Create feature contribution list
    contributions = pd.DataFrame({
        'feature': feature_names,
        'shap_value': values,
        'feature_value': X_single[0] if len(X_single.shape) > 1 else X_single
    }).sort_values('shap_value', key=abs, ascending=False)
    
    # Top contributors
    top_positive = contributions[contributions['shap_value'] > 0].head(5)
    top_negative = contributions[contributions['shap_value'] < 0].head(5)
    
    label_map = {0: 'Low', 1: 'Medium', 2: 'High'}
    
    explanation = {
        'predicted_class': label_map.get(prediction, str(prediction)),
        'prediction_probability': {label_map[i]: float(p) for i, p in enumerate(prediction_proba)},
        'top_risk_increasing_factors': [
            {
                'feature': row['feature'],
                'contribution': round(float(row['shap_value']), 4),
                'note': f"This feature contributed positively to the model's {label_map.get(class_idx, '')} risk prediction"
            }
            for _, row in top_positive.iterrows()
        ],
        'top_risk_decreasing_factors': [
            {
                'feature': row['feature'],
                'contribution': round(float(row['shap_value']), 4),
                'note': f"This feature contributed negatively (reduced) the model's {label_map.get(class_idx, '')} risk prediction"
            }
            for _, row in top_negative.iterrows()
        ],
        'all_contributions': contributions[['feature', 'shap_value']].to_dict('records'),
        'disclaimer': (
            "SHAP values show how each feature contributed to the MODEL'S prediction. "
            "They do not prove causal relationships between features and actual mine safety outcomes."
        )
    }
    
    return explanation

def save_shap_results(global_importance: pd.DataFrame, output_dir: str = None):
    """Save SHAP global importance results."""
    if output_dir is None:
        output_dir = os.path.join(MODELS_DIR, 'shap')
    os.makedirs(output_dir, exist_ok=True)
    
    global_importance.to_csv(
        os.path.join(output_dir, 'global_feature_importance.csv'), 
        index=False
    )
    
    logger.info(f"SHAP results saved to {output_dir}")
