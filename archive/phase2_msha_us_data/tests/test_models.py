"""
Coal Mine Safety Risk Forecasting System
Unit Tests — Model Training & Evaluation
"""

import pytest
import numpy as np
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from ml.models.train_models import (
    temporal_train_test_split,
    train_logistic_regression,
    train_random_forest,
    train_xgboost,
)
from ml.evaluation.model_evaluator import evaluate_model, compare_models, LABEL_NAMES
import pandas as pd


def make_train_test_data():
    """Create synthetic data for model training tests."""
    np.random.seed(42)
    n = 500
    X_train = np.random.randn(n, 10)
    y_train = np.random.choice([0, 1, 2], size=n, p=[0.5, 0.3, 0.2])
    X_test = np.random.randn(100, 10)
    y_test = np.random.choice([0, 1, 2], size=100, p=[0.5, 0.3, 0.2])
    return X_train, X_test, y_train, y_test


class TestTemporalSplit:
    """Test temporal train/test splitting."""

    def test_split_no_overlap(self):
        data = {
            'MINE_ID': list(range(100)) * 5,
            'CAL_YR': sorted(list(range(2016, 2021)) * 100),
            'risk_label_numeric': np.random.choice([0, 1, 2], size=500),
        }
        df = pd.DataFrame(data)

        train, test = temporal_train_test_split(
            df, train_end_year=2018, test_start_year=2019,
            test_end_year=2020, min_feature_year=2016
        )

        assert train['CAL_YR'].max() <= 2018
        assert test['CAL_YR'].min() >= 2019

    def test_no_data_leakage(self):
        data = {
            'MINE_ID': list(range(50)) * 10,
            'CAL_YR': sorted(list(range(2011, 2021)) * 50),
            'risk_label_numeric': np.random.choice([0, 1, 2], size=500),
        }
        df = pd.DataFrame(data)

        train, test = temporal_train_test_split(
            df, train_end_year=2018, test_start_year=2019,
            test_end_year=2020, min_feature_year=2011
        )

        train_years = set(train['CAL_YR'].unique())
        test_years = set(test['CAL_YR'].unique())
        assert train_years.isdisjoint(test_years), "Train and test years must not overlap"


class TestModelTraining:
    """Test that each model trains and predicts correctly."""

    def test_logistic_regression(self):
        X_train, X_test, y_train, y_test = make_train_test_data()
        model = train_logistic_regression(X_train, y_train)
        preds = model.predict(X_test)
        assert preds.shape == (100,)
        assert set(preds).issubset({0, 1, 2})

    def test_random_forest(self):
        X_train, X_test, y_train, y_test = make_train_test_data()
        model = train_random_forest(X_train, y_train)
        preds = model.predict(X_test)
        assert preds.shape == (100,)
        assert set(preds).issubset({0, 1, 2})

    def test_xgboost(self):
        X_train, X_test, y_train, y_test = make_train_test_data()
        model = train_xgboost(X_train, y_train)
        preds = model.predict(X_test)
        assert preds.shape == (100,)
        assert set(preds).issubset({0, 1, 2})

    def test_predict_proba(self):
        X_train, X_test, y_train, y_test = make_train_test_data()
        model = train_random_forest(X_train, y_train)
        probas = model.predict_proba(X_test)
        assert probas.shape == (100, 3)
        # Probabilities should sum to ~1
        np.testing.assert_allclose(probas.sum(axis=1), 1.0, atol=1e-5)


class TestModelEvaluation:
    """Test evaluation metric computation."""

    def test_evaluate_returns_required_keys(self):
        X_train, X_test, y_train, y_test = make_train_test_data()
        model = train_logistic_regression(X_train, y_train)
        metrics = evaluate_model(model, X_test, y_test, 'test_lr')

        required = ['accuracy', 'precision_macro', 'recall_macro',
                     'f1_macro', 'confusion_matrix', 'model_name']
        for key in required:
            assert key in metrics, f"Missing metric: {key}"

    def test_accuracy_in_valid_range(self):
        X_train, X_test, y_train, y_test = make_train_test_data()
        model = train_random_forest(X_train, y_train)
        metrics = evaluate_model(model, X_test, y_test, 'test_rf')
        assert 0 <= metrics['accuracy'] <= 1

    def test_compare_models(self):
        X_train, X_test, y_train, y_test = make_train_test_data()

        models = {
            'lr': train_logistic_regression(X_train, y_train),
            'rf': train_random_forest(X_train, y_train),
        }

        all_metrics = []
        for name, model in models.items():
            m = evaluate_model(model, X_test, y_test, name)
            all_metrics.append(m)

        comparison = compare_models(all_metrics)
        assert len(comparison) == 2
        assert 'accuracy' in comparison.columns
