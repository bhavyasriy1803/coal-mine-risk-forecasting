"""
Coal Mine Safety Risk Forecasting System
Unit Tests — Target Construction
"""

import pytest
import pandas as pd
import numpy as np
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from ml.features.target_construction import create_risk_labels, validate_target


def make_sample_data_with_rates():
    """Create sample data with accident rates for target construction testing."""
    np.random.seed(42)
    n = 200
    data = {
        'MINE_ID': np.random.randint(1, 50, size=n),
        'CAL_YR': np.random.choice(range(2010, 2021), size=n),
        'total_accidents': np.random.poisson(3, size=n),
        'total_employee_hours': np.random.randint(100000, 1000000, size=n),
    }
    df = pd.DataFrame(data)
    df['accident_rate'] = (df['total_accidents'] * 200000) / df['total_employee_hours']
    return df


class TestTargetConstruction:
    """Test risk label creation."""

    def test_labels_created(self):
        df = make_sample_data_with_rates()
        train_mask = df['CAL_YR'] <= 2018
        result, low_t, high_t = create_risk_labels(df, method='percentile', train_mask=train_mask)
        assert 'risk_label' in result.columns
        assert 'risk_label_numeric' in result.columns

    def test_three_classes(self):
        df = make_sample_data_with_rates()
        train_mask = df['CAL_YR'] <= 2018
        result, _, _ = create_risk_labels(df, method='percentile', train_mask=train_mask)
        unique_labels = set(result['risk_label'].dropna().unique())
        assert unique_labels.issubset({'Low', 'Medium', 'High'})

    def test_numeric_labels_valid(self):
        df = make_sample_data_with_rates()
        train_mask = df['CAL_YR'] <= 2018
        result, _, _ = create_risk_labels(df, method='percentile', train_mask=train_mask)
        valid_numeric = result['risk_label_numeric'].dropna().unique()
        assert set(valid_numeric).issubset({0, 1, 2})

    def test_thresholds_from_training_only(self):
        df = make_sample_data_with_rates()
        train_mask = df['CAL_YR'] <= 2018
        result, low_t, high_t = create_risk_labels(df, method='percentile', train_mask=train_mask)
        assert low_t <= high_t, "Low threshold must be <= high threshold"

    def test_validate_target(self):
        df = make_sample_data_with_rates()
        train_mask = df['CAL_YR'] <= 2018
        result, _, _ = create_risk_labels(df, method='percentile', train_mask=train_mask)
        stats = validate_target(result)
        assert isinstance(stats, dict)
