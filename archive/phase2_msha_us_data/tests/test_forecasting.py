"""
Coal Mine Safety Risk Forecasting System
Unit Tests — One-Year-Ahead Forecasting (target alignment & leakage)

A row keyed by CAL_YR = T must use only data from years <= T-1 as features,
and its label is the risk of year T. i.e. data up to year t forecasts t+1.
"""

import os
import sys

import joblib
import numpy as np
import pandas as pd
import pytest

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from ml.features.temporal_features import (
    create_all_features, create_forecast_rows, get_feature_columns,
)

YEARLY_COLS = [
    'total_accidents', 'fatalities', 'serious_injuries', 'days_lost', 'days_restricted',
    'total_employee_hours', 'total_employees', 'coal_production', 'accident_rate',
    'fatality_rate', 'total_inspections', 'total_violations', 'ss_violations',
    'inspection_hours', 'total_penalties',
]


def make_data(years_by_mine=None, seed=0):
    """Synthetic mine-year table; mine 3 has a gap (2012-2013 missing)."""
    rng = np.random.RandomState(seed)
    years_by_mine = years_by_mine or {
        1: list(range(2008, 2016)),
        2: list(range(2008, 2016)),
        3: [2008, 2009, 2010, 2011, 2014, 2015],
    }
    rows = []
    for mine, years in years_by_mine.items():
        for y in years:
            r = {'MINE_ID': mine, 'CAL_YR': y, 'mine_type': 'Underground', 'mine_name': f'M{mine}'}
            for c in YEARLY_COLS:
                r[c] = float(rng.randint(1, 1000))
            r['total_employee_hours'] = float(rng.randint(50_000, 500_000))
            r['accident_rate'] = r['total_accidents'] * 200000 / r['total_employee_hours']
            rows.append(r)
    return pd.DataFrame(rows)


class TestTargetAlignment:
    def test_features_for_T_come_from_T_minus_1(self):
        raw = make_data()
        feat = create_all_features(raw)
        src = raw.set_index(['MINE_ID', 'CAL_YR'])
        row = feat[(feat.MINE_ID == 1) & (feat.CAL_YR == 2012)].iloc[0]
        assert row['feature_year'] == 2011
        assert row['lag1_total_accidents'] == src.loc[(1, 2011), 'total_accidents']
        assert row['lag2_total_accidents'] == src.loc[(1, 2010), 'total_accidents']
        assert row['lag1_total_violations'] == src.loc[(1, 2011), 'total_violations']
        expected = src.loc[[(1, 2009), (1, 2010), (1, 2011)], 'accident_rate'].mean()
        assert row['rolling3_mean_accident_rate'] == pytest.approx(expected)

    def test_changing_year_T_outcomes_does_not_change_year_T_features(self):
        raw = make_data()
        base = create_all_features(raw)
        cols = get_feature_columns(base)
        mod = raw.copy()
        mask = mod.CAL_YR == 2013
        for c in YEARLY_COLS:
            mod.loc[mask, c] = mod.loc[mask, c] * 50 + 999
        changed = create_all_features(mod)
        a = base[base.CAL_YR == 2013].set_index('MINE_ID')[cols]
        b = changed[changed.CAL_YR == 2013].set_index('MINE_ID')[cols]
        pd.testing.assert_frame_equal(a, b)

    def test_no_unlagged_yearly_columns_in_features(self):
        feat = create_all_features(make_data())
        cols = get_feature_columns(feat)
        raw_cols = set(make_data().columns) - {'mine_type'}
        assert not (set(cols) & raw_cols), set(cols) & raw_cols
        for c in cols:
            assert c.startswith(('lag1_', 'lag2_', 'rolling3_')) or c in {
                'mine_type', 'has_lag2', 'accident_increasing', 'violation_increasing'
            } or c.replace('_pct', '') in {
                'accident_trend', 'accident_rate_trend', 'hours_change', 'employee_change',
                'violation_trend', 'inspection_trend', 'production_change'}, c


class TestMissingYears:
    def test_gap_is_not_bridged(self):
        feat = create_all_features(make_data())
        row = feat[(feat.MINE_ID == 3) & (feat.CAL_YR == 2014)].iloc[0]
        assert row['has_prev_year'] == 0
        assert pd.isna(row['lag1_total_accidents'])   # 2013 missing -> unknown, not 2011's value
        row15 = feat[(feat.MINE_ID == 3) & (feat.CAL_YR == 2015)].iloc[0]
        assert row15['has_prev_year'] == 1 and row15['has_lag2'] == 0

    def test_no_rows_invented(self):
        raw = make_data()
        feat = create_all_features(raw)
        assert len(feat) == len(raw)
        assert set(zip(feat.MINE_ID, feat.CAL_YR)) == set(zip(raw.MINE_ID, raw.CAL_YR))


class TestForecastRows:
    def test_forecast_row_is_last_year_plus_one(self):
        raw = make_data()
        fc = create_forecast_rows(raw)
        src = raw.set_index(['MINE_ID', 'CAL_YR'])
        assert len(fc) == raw.MINE_ID.nunique()
        for _, r in fc.iterrows():
            last = raw[raw.MINE_ID == r.MINE_ID].CAL_YR.max()
            assert r.CAL_YR == last + 1 and r.feature_year == last
            assert r.lag1_total_accidents == src.loc[(r.MINE_ID, last), 'total_accidents']
            assert pd.isna(r.get('total_accidents'))   # future outcome unknown


ARTIFACTS = os.path.join(PROJECT_ROOT, 'models', 'feature_names.pkl')
FORECAST_CSV = os.path.join(PROJECT_ROOT, 'data', 'processed', 'forecast_mine_year.csv')


@pytest.mark.skipif(not os.path.exists(FORECAST_CSV), reason="pipeline not run")
class TestTrainedArtifacts:
    def test_saved_feature_names_are_historical_only(self):
        names = joblib.load(ARTIFACTS)
        for n in names:
            assert (n.startswith(('lag1_', 'lag2_', 'rolling3_', 'mine_type_'))
                    or n in {'has_lag2', 'accident_increasing', 'violation_increasing'}
                    or n.replace('_pct', '') in {
                        'accident_trend', 'accident_rate_trend', 'hours_change', 'employee_change',
                        'violation_trend', 'inspection_trend', 'production_change'}), n

    def test_forecast_file_targets_next_year(self):
        fc = pd.read_csv(FORECAST_CSV)
        assert (fc.CAL_YR == fc.feature_year + 1).all()
        assert fc.MINE_ID.is_unique


@pytest.mark.skipif(not os.path.exists(FORECAST_CSV), reason="pipeline not run")
class TestForecastAPI:
    @pytest.fixture(scope='class')
    def client(self):
        from fastapi.testclient import TestClient
        from backend.app.main import app
        with TestClient(app) as c:   # runs startup -> loads models
            yield c

    def test_predict_returns_next_year(self, client):
        fc = pd.read_csv(FORECAST_CSV)
        mine = int(fc[fc.feature_year == 2025].MINE_ID.iloc[0])
        r = client.get(f'/api/predict/{mine}')
        assert r.status_code == 200, r.text
        d = r.json()
        assert d['last_data_year'] == 2025 and d['forecast_year'] == 2026
        assert d['predicted_risk'] in {'Low', 'Medium', 'High'}
        assert sum(d['probabilities'].values()) == pytest.approx(1, abs=1e-3)

    def test_all_models_predict(self, client):
        fc = pd.read_csv(FORECAST_CSV)
        mine = int(fc.MINE_ID.iloc[0])
        for m in ['logistic_regression', 'random_forest', 'xgboost']:
            r = client.get(f'/api/predict/{mine}?model_name={m}')
            assert r.status_code == 200, (m, r.text)
            assert r.json()['forecast_year'] == r.json()['last_data_year'] + 1

    def test_whatif_years_are_forecast_years(self, client):
        fc = pd.read_csv(FORECAST_CSV)
        row = fc[fc.feature_year == 2025].iloc[0]
        d = client.get(f'/api/whatif/years/{int(row.MINE_ID)}').json()
        assert d['years'][0] == 2026
        r = client.post('/api/whatif', json={'mine_id': int(row.MINE_ID), 'cal_yr': 2026,
                                             'changes': {'lag1_total_violations': 0}})
        assert r.status_code == 200, r.text
        assert r.json()['last_data_year'] == 2025
