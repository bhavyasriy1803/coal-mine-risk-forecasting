"""
MineSight — Coal Mine Safety Risk Forecasting System
Master Pipeline

Runs the complete ML pipeline end-to-end:
1. Data integration
2. Feature engineering
3. Target construction
4. Temporal train/test split
5. Model training (Decision Tree, Logistic Regression, Random Forest, XGBoost, Voting Ensemble, LightGBM)
6. Model evaluation
7. Save models and results

Usage:
    python run_pipeline.py
"""

import os
import sys
import logging
import pandas as pd
import numpy as np

# Add project root to path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)

from ml.preprocessing.data_integrator import create_integrated_dataset
from ml.features.temporal_features import create_all_features, get_feature_columns, create_forecast_rows
from ml.features.target_construction import create_risk_labels, validate_target
from ml.models.train_models import (
    temporal_train_test_split, prepare_features,
    train_decision_tree, train_logistic_regression, train_random_forest, train_random_forest_tuned,
    train_xgboost, train_voting_ensemble, train_lightgbm,
    save_models
)
from ml.evaluation.model_evaluator import evaluate_model, compare_models, save_evaluation_results

# Configuration
YEAR_MIN = 2000
YEAR_MAX = 2025
MIN_EMPLOYEE_HOURS = 2000
# All years below are TARGET (forecast) years. A row for target year T uses
# features from years <= T-1 only, i.e. data up to year t forecasts year t+1.
TRAIN_END_YEAR = 2020    # train targets 2003-2020 (features 2002-2019)
TEST_START_YEAR = 2021   # test targets 2021-2024 (features 2020-2023)
TEST_END_YEAR = 2024
MIN_FEATURE_YEAR = 2003  # first target year with 2+ years of lag history

RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)


def main():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    logger = logging.getLogger(__name__)
    
    logger.info("=" * 70)
    logger.info("MINESIGHT — COAL MINE SAFETY RISK FORECASTING PIPELINE")
    logger.info("=" * 70)
    
    # ===== STEP 1: DATA INTEGRATION =====
    logger.info("\n" + "=" * 70)
    logger.info("STEP 1: DATA INTEGRATION")
    logger.info("=" * 70)
    
    processed_path = os.path.join(PROJECT_ROOT, 'data', 'processed', 'integrated_mine_year.csv')
    
    if os.path.exists(processed_path):
        logger.info("Loading existing integrated dataset...")
        integrated = pd.read_csv(processed_path)
    else:
        integrated = create_integrated_dataset(
            year_min=YEAR_MIN,
            year_max=YEAR_MAX,
            min_employee_hours=MIN_EMPLOYEE_HOURS
        )
    
    logger.info(f"Integrated dataset: {integrated.shape}")
    
    # ===== STEP 2: FEATURE ENGINEERING =====
    logger.info("\n" + "=" * 70)
    logger.info("STEP 2: FEATURE ENGINEERING")
    logger.info("=" * 70)
    
    featured = create_all_features(integrated)
    
    # ===== STEP 3: TARGET CONSTRUCTION =====
    logger.info("\n" + "=" * 70)
    logger.info("STEP 3: TARGET CONSTRUCTION")
    logger.info("=" * 70)
    
    # Create train mask for percentile calculation (use training rows only:
    # training target years AND a real previous-year record to forecast from)
    train_mask = (
        (featured['CAL_YR'] >= MIN_FEATURE_YEAR) & 
        (featured['CAL_YR'] <= TRAIN_END_YEAR) &
        (featured['has_prev_year'] == 1)
    )
    
    featured, low_thresh, high_thresh = create_risk_labels(
        featured, method='percentile', train_mask=train_mask
    )
    
    target_stats = validate_target(featured)
    logger.info(f"Target validation: {target_stats}")
    
    # Save featured dataset
    featured_path = os.path.join(PROJECT_ROOT, 'data', 'processed', 'featured_mine_year.csv')
    featured.to_csv(featured_path, index=False)
    logger.info(f"Saved featured dataset to {featured_path}")
    
    # Forecast rows: one per mine for (last recorded year + 1), built from
    # history only. Used by the API for genuine next-year forecasts.
    forecast_rows = create_forecast_rows(integrated)
    forecast_path = os.path.join(PROJECT_ROOT, 'data', 'processed', 'forecast_mine_year.csv')
    forecast_rows.to_csv(forecast_path, index=False)
    logger.info(f"Saved {len(forecast_rows):,} forecast rows to {forecast_path}")
    
    # Only rows whose mine has a real record in the previous year can be
    # forecast (no bridging across missing years, no invented history).
    model_df = featured[featured['has_prev_year'] == 1].copy()
    logger.info(f"Rows usable for forecasting (previous-year record exists): "
                f"{len(model_df):,} of {len(featured):,}")
    
    # ===== STEP 4: TEMPORAL SPLIT =====
    logger.info("\n" + "=" * 70)
    logger.info("STEP 4: TEMPORAL TRAIN/TEST SPLIT")
    logger.info("=" * 70)
    
    train_df, test_df = temporal_train_test_split(
        model_df,
        train_end_year=TRAIN_END_YEAR,
        test_start_year=TEST_START_YEAR,
        test_end_year=TEST_END_YEAR,
        min_feature_year=MIN_FEATURE_YEAR
    )
    
    # Get feature columns
    feature_cols = get_feature_columns(featured)
    logger.info(f"Feature columns ({len(feature_cols)}): {feature_cols[:10]}...")
    
    # ===== STEP 5: PREPARE FEATURES =====
    logger.info("\n" + "=" * 70)
    logger.info("STEP 5: PREPARE FEATURES")
    logger.info("=" * 70)
    
    X_train, X_test, y_train, y_test, scaler, feature_names, X_train_raw = prepare_features(
        train_df, test_df, feature_cols
    )
    
    # ===== STEP 6: MODEL TRAINING =====
    logger.info("\n" + "=" * 70)
    logger.info("STEP 6: MODEL TRAINING")
    logger.info("=" * 70)
    
    models = {}
    
    # Model 1: Decision Tree (simple baseline)
    models['decision_tree'] = train_decision_tree(X_train, y_train)
    
    # Model 2: Logistic Regression
    models['logistic_regression'] = train_logistic_regression(X_train, y_train)
    
    # Model 3: Random Forest
    # Note: GridSearchCV tuning was tested (train_random_forest_tuned) but the
    # original parameters performed equally well on the test set, confirming
    # they are near-optimal. Best CV params: max_depth=20, min_samples_leaf=3,
    # min_samples_split=10, n_estimators=300 (CV F1 macro: 0.6599).
    models['random_forest'] = train_random_forest(X_train, y_train)
    
    # Model 4: XGBoost
    models['xgboost'] = train_xgboost(X_train, y_train)
    
    # Model 5: LightGBM (optional — skipped if not installed)
    lgbm_model = train_lightgbm(X_train, y_train)
    if lgbm_model is not None:
        models['lightgbm'] = lgbm_model
    
    # Model 6: Voting Ensemble (LR + RF + XGB soft voting)
    voting_model = train_voting_ensemble(X_train, y_train, models)
    if voting_model is not None:
        models['voting_ensemble'] = voting_model
    
    # ===== STEP 7: MODEL EVALUATION =====
    logger.info("\n" + "=" * 70)
    logger.info("STEP 7: MODEL EVALUATION")
    logger.info("=" * 70)
    
    all_metrics = []
    for name, model in models.items():
        metrics = evaluate_model(model, X_test, y_test, name)
        all_metrics.append(metrics)
    
    comparison = compare_models(all_metrics)
    
    # Model selection: macro F1 first (balanced across classes), then
    # High-risk recall (missing a high-risk mine is the costliest error).
    best = max(all_metrics, key=lambda m: (round(m['f1_macro'], 3), m.get('recall_High', 0)))
    best_model_name = best['model_name']
    logger.info(f"Selected model (macro F1, then High recall): {best_model_name}")
    
    # ===== STEP 8: SAVE EVERYTHING =====
    logger.info("\n" + "=" * 70)
    logger.info("STEP 8: SAVING MODELS AND RESULTS")
    logger.info("=" * 70)
    
    thresholds = {
        'low_threshold': low_thresh,
        'high_threshold': high_thresh,
        'method': 'percentile',
        'train_years': f'{MIN_FEATURE_YEAR}-{TRAIN_END_YEAR}',
        'test_years': f'{TEST_START_YEAR}-{TEST_END_YEAR}'
    }
    
    save_models(models, scaler, feature_names, thresholds)
    
    eval_dir = os.path.join(PROJECT_ROOT, 'models', 'evaluation')
    save_evaluation_results(all_metrics, comparison, eval_dir)
    
    # Save train/test metadata
    metadata = {
        'train_shape': list(X_train.shape),
        'test_shape': list(X_test.shape),
        'train_years': f'{MIN_FEATURE_YEAR}-{TRAIN_END_YEAR}',
        'test_years': f'{TEST_START_YEAR}-{TEST_END_YEAR}',
        'n_features': len(feature_names),
        'feature_names': feature_names,
        'random_seed': RANDOM_SEED,
        'target_thresholds': thresholds,
        'task': 'one-year-ahead forecast: features from years <= t predict risk in year t+1',
        'best_model': best_model_name,
        'selection_rule': 'highest macro F1, tie-break on High-risk recall',
    }
    
    import json
    with open(os.path.join(PROJECT_ROOT, 'models', 'pipeline_metadata.json'), 'w') as f:
        json.dump(metadata, f, indent=2)
    
    # Refresh cached global SHAP importance (old cache belongs to the old model)
    try:
        from ml.explainability.shap_explainer import (
            get_shap_explainer, compute_shap_values, get_global_feature_importance, save_shap_results)
        rng = np.random.RandomState(RANDOM_SEED)
        idx = rng.choice(len(X_test), size=min(500, len(X_test)), replace=False)
        explainer = get_shap_explainer(models['random_forest'], X_test[idx], 'random_forest')
        shap_values = compute_shap_values(explainer, X_test[idx], 'random_forest')
        save_shap_results(get_global_feature_importance(shap_values, feature_names, class_idx=2))
        logger.info("Refreshed global SHAP importance")
    except Exception as e:
        logger.warning(f"SHAP refresh failed: {e}")
    
    # ===== FINAL SUMMARY =====
    logger.info("\n" + "=" * 70)
    logger.info("PIPELINE COMPLETE")
    logger.info("=" * 70)
    logger.info(f"Total mine-year records: {len(featured):,}")
    logger.info(f"Training set: {X_train.shape[0]:,} rows, {X_train.shape[1]} features")
    logger.info(f"Test set: {X_test.shape[0]:,} rows")
    logger.info(f"Models trained: {list(models.keys())}")
    logger.info(f"Risk thresholds: LOW < {low_thresh:.2f}, HIGH > {high_thresh:.2f}")
    logger.info("\nModel Comparison:")
    print(comparison.to_string(index=False))
    logger.info("=" * 70)


if __name__ == '__main__':
    main()
