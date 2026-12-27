"""
Model training: Decision Tree, Logistic Regression, Random Forest, XGBoost, Voting Ensemble, LightGBM.
Temporal split: Train 2003-2020, Test 2021-2024.
"""

import pandas as pd
import numpy as np
import os
import joblib
import logging
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import GridSearchCV
from xgboost import XGBClassifier

logger = logging.getLogger(__name__)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODELS_DIR = os.path.join(PROJECT_ROOT, 'models')


def temporal_train_test_split(
    df: pd.DataFrame,
    train_end_year: int = 2020,
    test_start_year: int = 2021,
    test_end_year: int = 2024,
    min_feature_year: int = 2003
) -> tuple:
    """Chronological train/test split. Returns (train_df, test_df)."""
    logger.info(f"Temporal split: Train [{min_feature_year}-{train_end_year}], "
                f"Test [{test_start_year}-{test_end_year}]")
    
    train = df[(df['CAL_YR'] >= min_feature_year) & (df['CAL_YR'] <= train_end_year)].copy()
    test = df[(df['CAL_YR'] >= test_start_year) & (df['CAL_YR'] <= test_end_year)].copy()
    
    logger.info(f"  Train: {len(train):,} rows ({train['MINE_ID'].nunique()} mines)")
    logger.info(f"  Test:  {len(test):,} rows ({test['MINE_ID'].nunique()} mines)")
    
    return train, test


def prepare_features(
    train_df: pd.DataFrame,
    test_df: pd.DataFrame,
    feature_cols: list,
    target_col: str = 'risk_label_numeric'
) -> tuple:
    """Scale features (fit on train only), one-hot encode categoricals, return arrays."""
    logger.info("Preparing features...")
    
    # Identify categorical and numeric columns
    # Note: pandas 3.x uses 'str'/'string' dtype instead of 'object'
    categorical_cols = []
    numeric_cols = []
    
    for col in feature_cols:
        if col in train_df.columns:
            dtype = train_df[col].dtype
            if pd.api.types.is_numeric_dtype(dtype):
                numeric_cols.append(col)
            else:
                categorical_cols.append(col)
    
    # One-hot encode categorical features
    if categorical_cols:
        train_encoded = pd.get_dummies(train_df[categorical_cols], drop_first=True)
        test_encoded = pd.get_dummies(test_df[categorical_cols], drop_first=True)
        
        # Align columns (test may have different categories)
        train_encoded, test_encoded = train_encoded.align(test_encoded, join='left', axis=1, fill_value=0)
        
        all_feature_cols = numeric_cols + list(train_encoded.columns)
        
        X_train = pd.concat([train_df[numeric_cols].reset_index(drop=True), 
                             train_encoded.reset_index(drop=True)], axis=1)
        X_test = pd.concat([test_df[numeric_cols].reset_index(drop=True), 
                            test_encoded.reset_index(drop=True)], axis=1)
    else:
        all_feature_cols = numeric_cols
        X_train = train_df[numeric_cols].copy()
        X_test = test_df[numeric_cols].copy()
    
    y_train = train_df[target_col].values
    y_test = test_df[target_col].values
    
    # Handle missing values - fill with 0 for lag features (mine didn't exist)
    X_train = X_train.fillna(0)
    X_test = X_test.fillna(0)
    
    # Handle infinite values
    X_train = X_train.replace([np.inf, -np.inf], 0)
    X_test = X_test.replace([np.inf, -np.inf], 0)
    
    # Scale numeric features (fit on train only)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    feature_names = list(X_train.columns)
    
    logger.info(f"  Features: {len(feature_names)}")
    logger.info(f"  X_train shape: {X_train_scaled.shape}")
    logger.info(f"  X_test shape: {X_test_scaled.shape}")
    logger.info(f"  y_train distribution: {np.bincount(y_train.astype(int))}")
    logger.info(f"  y_test distribution: {np.bincount(y_test.astype(int))}")
    
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler, feature_names, X_train


def train_logistic_regression(X_train, y_train, class_weight='balanced'):
    """Train Logistic Regression baseline model."""
    logger.info("Training Logistic Regression...")
    
    model = LogisticRegression(
        max_iter=1000,
        solver='lbfgs',
        class_weight=class_weight,
        random_state=42,
        C=1.0
    )
    model.fit(X_train, y_train)
    
    logger.info("  Logistic Regression trained")
    return model


def train_random_forest(X_train, y_train, class_weight='balanced'):
    """Train Random Forest Classifier."""
    logger.info("Training Random Forest...")
    
    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=15,
        min_samples_split=10,
        min_samples_leaf=5,
        class_weight=class_weight,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)
    
    logger.info("  Random Forest trained")
    return model


def train_random_forest_tuned(X_train, y_train, class_weight='balanced'):
    """
    Train Random Forest with GridSearchCV hyperparameter tuning.
    Uses 5-fold cross-validation on training data only.
    """
    from sklearn.model_selection import GridSearchCV
    
    logger.info("Training Random Forest with hyperparameter tuning (GridSearchCV)...")
    
    param_grid = {
        'n_estimators': [200, 300, 500],
        'max_depth': [10, 15, 20],
        'min_samples_split': [5, 10, 20],
        'min_samples_leaf': [3, 5, 10],
    }
    
    base_model = RandomForestClassifier(
        class_weight=class_weight,
        random_state=42,
        n_jobs=-1
    )
    
    grid_search = GridSearchCV(
        estimator=base_model,
        param_grid=param_grid,
        cv=5,
        scoring='f1_macro',
        n_jobs=-1,
        verbose=0,
        refit=True
    )
    
    grid_search.fit(X_train, y_train)
    
    logger.info(f"  Best parameters: {grid_search.best_params_}")
    logger.info(f"  Best CV F1 macro: {grid_search.best_score_:.4f}")
    logger.info(f"  Random Forest (tuned) trained")
    
    return grid_search.best_estimator_



def train_xgboost(X_train, y_train, num_classes=3):
    """Train XGBoost Classifier with class-balanced sample weights."""
    logger.info("Training XGBoost...")
    
    # Compute sample weights for class imbalance
    class_counts = np.bincount(y_train.astype(int))
    total = len(y_train)
    sample_weights = np.array([total / (num_classes * class_counts[int(y)]) for y in y_train])
    
    model = XGBClassifier(
        n_estimators=200,
        max_depth=6,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        objective='multi:softprob',
        eval_metric='mlogloss',
        random_state=42,
        verbosity=0
    )
    model.fit(X_train, y_train, sample_weight=sample_weights)
    
    logger.info("  XGBoost trained")
    return model




def train_decision_tree(X_train, y_train, class_weight='balanced'):
    """Train a Decision Tree baseline classifier."""
    logger.info("Training Decision Tree (baseline)...")
    
    model = DecisionTreeClassifier(
        max_depth=10,
        min_samples_split=20,
        min_samples_leaf=10,
        class_weight=class_weight,
        random_state=42
    )
    model.fit(X_train, y_train)
    
    logger.info("  Decision Tree trained")
    return model


def train_voting_ensemble(X_train, y_train, models_dict: dict):
    """
    Train a Voting Classifier combining pre-trained LR, RF, and XGBoost.
    Uses soft voting (probability-weighted) since all three models
    support predict_proba.
    """
    logger.info("Training Voting Ensemble (LR + RF + XGB)...")
    
    # Build estimators from already-trained models
    estimators = []
    for name in ['logistic_regression', 'random_forest', 'xgboost']:
        if name in models_dict:
            estimators.append((name, models_dict[name]))
    
    if len(estimators) < 2:
        logger.warning("  Not enough component models for voting ensemble")
        return None
    
    # VotingClassifier with soft voting
    ensemble = VotingClassifier(
        estimators=estimators,
        voting='soft'
    )
    # sklearn VotingClassifier needs to be fit, but we already have fitted
    # sub-models. We can set them directly and skip redundant fitting.
    ensemble.estimators_ = [m for _, m in estimators]
    ensemble.le_ = None  # Not used for integer labels
    ensemble.classes_ = np.unique(y_train)
    
    # Verify it works
    try:
        _ = ensemble.predict(X_train[:5])
        logger.info("  Voting Ensemble ready (soft voting)")
    except Exception as e:
        logger.warning(f"  Voting Ensemble validation failed: {e}")
        # Fall back to re-fitting
        logger.info("  Re-fitting Voting Ensemble...")
        ensemble = VotingClassifier(
            estimators=estimators,
            voting='soft'
        )
        ensemble.fit(X_train, y_train)
        logger.info("  Voting Ensemble trained via re-fit")
    
    return ensemble


def train_lightgbm(X_train, y_train, num_classes=3):
    """Train LightGBM Classifier with class-balanced sample weights."""
    try:
        from lightgbm import LGBMClassifier
    except ImportError:
        logger.warning("  LightGBM not installed; skipping. Install with: pip install lightgbm")
        return None
    
    logger.info("Training LightGBM...")
    
    # Compute sample weights for class imbalance
    class_counts = np.bincount(y_train.astype(int))
    total = len(y_train)
    sample_weights = np.array([total / (num_classes * class_counts[int(y)]) for y in y_train])
    
    model = LGBMClassifier(
        n_estimators=200,
        max_depth=8,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        objective='multiclass',
        num_class=num_classes,
        random_state=42,
        verbosity=-1,
        force_col_wise=True
    )
    model.fit(X_train, y_train, sample_weight=sample_weights)
    
    logger.info("  LightGBM trained")
    return model

def save_models(models: dict, scaler, feature_names: list, thresholds: dict):
    """Save trained models, scaler, feature names, and thresholds to disk."""
    os.makedirs(MODELS_DIR, exist_ok=True)
    
    for name, model in models.items():
        path = os.path.join(MODELS_DIR, f'{name}.pkl')
        joblib.dump(model, path)
        logger.info(f"  Saved {name} to {path}")
    
    joblib.dump(scaler, os.path.join(MODELS_DIR, 'scaler.pkl'))
    joblib.dump(feature_names, os.path.join(MODELS_DIR, 'feature_names.pkl'))
    joblib.dump(thresholds, os.path.join(MODELS_DIR, 'thresholds.pkl'))
    
    logger.info(f"  All models and artifacts saved to {MODELS_DIR}")


def load_trained_model(model_name: str):
    """Load a saved model by name."""
    path = os.path.join(MODELS_DIR, f'{model_name}.pkl')
    if not os.path.exists(path):
        raise FileNotFoundError(f"Model not found: {path}")
    return joblib.load(path)


def load_preprocessing_artifacts():
    """Load scaler, feature names, and thresholds."""
    scaler = joblib.load(os.path.join(MODELS_DIR, 'scaler.pkl'))
    feature_names = joblib.load(os.path.join(MODELS_DIR, 'feature_names.pkl'))
    thresholds = joblib.load(os.path.join(MODELS_DIR, 'thresholds.pkl'))
    return scaler, feature_names, thresholds
