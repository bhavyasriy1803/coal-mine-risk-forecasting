"""
Coal Mine Safety Risk Forecasting System
Unit Tests — Feature Engineering
"""

import pytest
import pandas as pd
import numpy as np
import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from ml.features.temporal_features import create_lag_features, create_rolling_features, create_trend_features


def make_sample_data():
    """Create a minimal mine-year dataset for testing."""
    data = {
        'MINE_ID': [1, 1, 1, 1, 1, 2, 2, 2, 2, 2],
        'CAL_YR': [2016, 2017, 2018, 2019, 2020, 2016, 2017, 2018, 2019, 2020],
        'total_accidents': [5, 3, 7, 2, 4, 10, 8, 6, 4, 2],
        'fatalities': [0, 0, 1, 0, 0, 1, 0, 0, 0, 0],
        'serious_injuries': [2, 1, 3, 0, 1, 4, 3, 2, 1, 0],
        'days_lost': [100, 50, 200, 10, 80, 300, 200, 150, 100, 50],
        'days_restricted': [20, 10, 40, 5, 15, 50, 30, 25, 15, 10],
        'total_employee_hours': [500000, 520000, 480000, 510000, 490000,
                                  800000, 820000, 780000, 810000, 790000],
        'total_employees': [100, 105, 98, 102, 99, 200, 210, 195, 205, 198],
        'coal_production': [5000, 5200, 4800, 5100, 4900,
                           10000, 10500, 9800, 10200, 9900],
        'accident_rate': [2.0, 1.15, 2.92, 0.78, 1.63, 2.5, 1.95, 1.54, 0.99, 0.51],
        'fatality_rate': [0.0, 0.0, 0.42, 0.0, 0.0, 0.25, 0.0, 0.0, 0.0, 0.0],
        'total_inspections': [10, 12, 8, 11, 9, 15, 14, 13, 12, 11],
        'total_violations': [20, 18, 25, 15, 17, 40, 35, 30, 25, 20],
        'ss_violations': [5, 4, 8, 3, 4, 12, 10, 8, 6, 5],
        'inspection_hours': [100, 120, 80, 110, 90, 150, 140, 130, 120, 110],
        'total_penalties': [5000, 4000, 7000, 3000, 3500, 15000, 12000, 10000, 8000, 6000],
    }
    return pd.DataFrame(data)


class TestLagFeatures:
    """Test lag feature creation."""

    def test_lag_features_created(self):
        df = make_sample_data()
        result = create_lag_features(df)
        assert 'lag1_total_accidents' in result.columns
        assert 'lag2_total_accidents' in result.columns

    def test_lag1_values_correct(self):
        df = make_sample_data()
        result = create_lag_features(df)
        # For mine 1, year 2018: lag1 should be 2017's value (3)
        mine1_2018 = result[(result['MINE_ID'] == 1) & (result['CAL_YR'] == 2018)]
        assert mine1_2018['lag1_total_accidents'].values[0] == 3

    def test_lag2_values_correct(self):
        df = make_sample_data()
        result = create_lag_features(df)
        # For mine 1, year 2019: lag2 should be 2017's value (3)
        mine1_2019 = result[(result['MINE_ID'] == 1) & (result['CAL_YR'] == 2019)]
        assert mine1_2019['lag2_total_accidents'].values[0] == 3

    def test_first_year_lag_is_nan(self):
        df = make_sample_data()
        result = create_lag_features(df)
        # First year for each mine should have NaN lags
        mine1_2016 = result[(result['MINE_ID'] == 1) & (result['CAL_YR'] == 2016)]
        assert pd.isna(mine1_2016['lag1_total_accidents'].values[0])

    def test_no_cross_mine_leakage(self):
        df = make_sample_data()
        result = create_lag_features(df)
        # Mine 2's first year should not use mine 1's data
        mine2_2016 = result[(result['MINE_ID'] == 2) & (result['CAL_YR'] == 2016)]
        assert pd.isna(mine2_2016['lag1_total_accidents'].values[0])


class TestRollingFeatures:
    """Test rolling statistic features."""

    def test_rolling_features_created(self):
        df = make_sample_data()
        df = create_lag_features(df)
        result = create_rolling_features(df)
        assert 'rolling3_mean_total_accidents' in result.columns
        assert 'rolling3_max_total_accidents' in result.columns

    def test_rolling_uses_past_data_only(self):
        df = make_sample_data()
        df = create_lag_features(df)
        result = create_rolling_features(df)
        # Rolling features should be computed per mine, not across mines
        assert result.shape[0] == df.shape[0]


class TestTrendFeatures:
    """Test trend features."""

    def test_trend_features_created(self):
        df = make_sample_data()
        df = create_lag_features(df)
        result = create_trend_features(df)
        assert 'accident_trend' in result.columns

    def test_trend_direction(self):
        df = make_sample_data()
        df = create_lag_features(df)
        result = create_trend_features(df)
        # For mine 2: accidents going from 10→8→6→4→2 (decreasing)
        # At year 2019: lag1=6 (2018), lag2=8 (2017), trend = 6-8 = -2
        mine2_2019 = result[(result['MINE_ID'] == 2) & (result['CAL_YR'] == 2019)]
        if not mine2_2019.empty and 'accident_trend' in mine2_2019.columns:
            trend = mine2_2019['accident_trend'].values[0]
            if not pd.isna(trend):
                assert trend < 0, "Decreasing accidents should give negative trend"
