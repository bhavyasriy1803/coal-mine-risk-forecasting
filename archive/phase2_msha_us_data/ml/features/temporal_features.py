"""
Coal Mine Safety Risk Forecasting System
Temporal Feature Engineering Module

Creates lag features, rolling statistics, and trend features
from the integrated mine-year dataset.

CRITICAL: All features for predicting year T use ONLY information
from years before T. No future information leakage.

Feature Categories:
    1. Lag Features (t-1, t-2): Previous year values
    2. Rolling Statistics: 2-3 year rolling averages
    3. Trend Features: Year-over-year changes and slopes
    4. Rate Features: Per-employee-hour rates
"""

import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)

def create_lag_features(df: pd.DataFrame) -> pd.DataFrame:
    
    logger.info("Creating lag features...")
    
    df = df.sort_values(['MINE_ID', 'CAL_YR']).copy()
    
    # Columns to lag
    lag_cols = [
        'total_accidents', 'fatalities', 'serious_injuries',
        'days_lost', 'days_restricted',
        'total_employee_hours', 'total_employees', 'coal_production',
        'accident_rate', 'fatality_rate'
    ]
    
    # Add inspection and violation columns if present
    optional_lag = ['total_inspections', 'total_violations', 'ss_violations', 
                    'inspection_hours', 'total_penalties']
    lag_cols.extend([c for c in optional_lag if c in df.columns])
    
    # Add hazard columns if present
    hazard_cols = [c for c in df.columns if c.startswith('hazard_')]
    lag_cols.extend(hazard_cols)
    
    # Create lags within each mine
    for col in lag_cols:
        if col in df.columns:
            df[f'lag1_{col}'] = df.groupby('MINE_ID')[col].shift(1)
            df[f'lag2_{col}'] = df.groupby('MINE_ID')[col].shift(2)
    
    logger.info(f"  Created lag features for {len(lag_cols)} columns (lag1, lag2)")
    return df

def create_rolling_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create rolling window statistics (2-year and 3-year).
    
    Uses only past data (closed window on the left).
    

    """
    logger.info("Creating rolling features...")
    
    df = df.sort_values(['MINE_ID', 'CAL_YR']).copy()
    
    rolling_cols = ['total_accidents', 'accident_rate', 'fatalities', 'days_lost']
    optional_rolling = ['total_violations', 'ss_violations', 'total_inspections']
    rolling_cols.extend([c for c in optional_rolling if c in df.columns])
    
    for col in rolling_cols:
        if col in df.columns:
            # Rolling 3-year mean of PAST years (shift 1 to exclude current year)
            df[f'rolling3_mean_{col}'] = (
                df.groupby('MINE_ID')[col]
                .transform(lambda x: x.shift(1).rolling(window=3, min_periods=2).mean())
            )
            
            # Rolling 3-year max of PAST years
            df[f'rolling3_max_{col}'] = (
                df.groupby('MINE_ID')[col]
                .transform(lambda x: x.shift(1).rolling(window=3, min_periods=2).max())
            )
    
    logger.info(f"  Created rolling features for {len(rolling_cols)} columns")
    return df

def create_trend_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create year-over-year change and trend features.
    

    """
    logger.info("Creating trend features...")
    
    df = df.sort_values(['MINE_ID', 'CAL_YR']).copy()
    
    # Absolute changes (t-1 vs t-2)
    trend_pairs = [
        ('lag1_total_accidents', 'lag2_total_accidents', 'accident_trend'),
        ('lag1_accident_rate', 'lag2_accident_rate', 'accident_rate_trend'),
        ('lag1_total_employee_hours', 'lag2_total_employee_hours', 'hours_change'),
        ('lag1_total_employees', 'lag2_total_employees', 'employee_change'),
    ]
    
    # Add optional trend pairs
    if 'lag1_total_violations' in df.columns:
        trend_pairs.append(
            ('lag1_total_violations', 'lag2_total_violations', 'violation_trend')
        )
    if 'lag1_total_inspections' in df.columns:
        trend_pairs.append(
            ('lag1_total_inspections', 'lag2_total_inspections', 'inspection_trend')
        )
    if 'lag1_coal_production' in df.columns:
        trend_pairs.append(
            ('lag1_coal_production', 'lag2_coal_production', 'production_change')
        )
    
    for lag1_col, lag2_col, name in trend_pairs:
        if lag1_col in df.columns and lag2_col in df.columns:
            # Absolute change
            df[name] = df[lag1_col] - df[lag2_col]
            
            # Percentage change (avoid division by zero)
            df[f'{name}_pct'] = np.where(
                df[lag2_col] > 0,
                (df[lag1_col] - df[lag2_col]) / df[lag2_col],
                0
            )
    
    # Trend direction flags
    if 'accident_trend' in df.columns:
        df['accident_increasing'] = (df['accident_trend'] > 0).astype(int)
    if 'violation_trend' in df.columns:
        df['violation_increasing'] = (df['violation_trend'] > 0).astype(int)
    
    logger.info("  Created trend features")
    return df

def create_rate_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create rate-based features (normalized by employee hours).
    Uses lagged values to prevent temporal leakage.
    

    """
    logger.info("Creating rate features...")
    
    hours_col = 'lag1_total_employee_hours'
    
    if hours_col in df.columns:
        safe_hours = df[hours_col].replace(0, np.nan)
        
        if 'lag1_total_violations' in df.columns:
            df['lag1_violation_rate'] = (
                df['lag1_total_violations'] * 200000 / safe_hours
            )
        
        if 'lag1_ss_violations' in df.columns:
            df['lag1_ss_violation_rate'] = (
                df['lag1_ss_violations'] * 200000 / safe_hours
            )
        
        if 'lag1_total_inspections' in df.columns:
            df['lag1_inspection_rate'] = (
                df['lag1_total_inspections'] * 200000 / safe_hours
            )
    
    # Severity rate (days lost per accident)
    if 'lag1_days_lost' in df.columns and 'lag1_total_accidents' in df.columns:
        df['lag1_severity_rate'] = np.where(
            df['lag1_total_accidents'] > 0,
            df['lag1_days_lost'] / df['lag1_total_accidents'],
            0
        )
    
    logger.info("  Created rate features")
    return df

# Columns describing the mine itself (not yearly outcomes). Copied onto the
# forecast placeholder row so the mine can be identified/one-hot encoded.
STATIC_COLUMNS = [
    'mine_name', 'state', 'mine_type', 'mine_name_static', 'current_mine_type',
    'mine_status', 'state_static', 'county', 'latitude', 'longitude',
    'gas_category', 'methane_liberation', 'current_employees',
]


def _reindex_consecutive_years(df: pd.DataFrame) -> pd.DataFrame:
    """
    Insert empty (all-NaN) placeholder rows for years missing inside each
    mine's active span so that shift(1) really means "previous calendar
    year" and never silently reaches back across a gap. Placeholder rows are
    flagged with _gap_row=1 and removed after feature creation; no values
    are invented for them.
    """
    df = df.copy()
    df['_gap_row'] = 0
    spans = df.groupby('MINE_ID')['CAL_YR'].agg(['min', 'max'])
    full_index = pd.MultiIndex.from_tuples(
        [(m, y) for m, (lo, hi) in spans.iterrows() for y in range(int(lo), int(hi) + 1)],
        names=['MINE_ID', 'CAL_YR']
    )
    df = df.set_index(['MINE_ID', 'CAL_YR']).reindex(full_index).reset_index()
    df['_gap_row'] = df['_gap_row'].fillna(1).astype(int)
    return df


def create_all_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Master function: create all temporal features.

    Forecast alignment (one-year-ahead):
        A row keyed by CAL_YR = T holds ONLY information from years <= T-1
        in its feature columns (lag1 = T-1, lag2 = T-2, rolling windows over
        T-3..T-1, trends = lag1 - lag2). Its target is the risk of year T.
        So data observed up to year t (= T-1) forecasts year t+1 (= T).
        `feature_year` = T-1 records the last historical year used.

    Missing years inside a mine's history are treated as missing (NaN), not
    bridged: `has_prev_year` is 1 only if the mine has a real record for
    T-1, `has_lag2` only if it also has one for T-2.
    """
    logger.info("=" * 60)
    logger.info("CREATING ALL TEMPORAL FEATURES")
    logger.info("=" * 60)

    df = _reindex_consecutive_years(df)

    df = create_lag_features(df)
    df = create_rolling_features(df)
    df = create_trend_features(df)
    df = create_rate_features(df)

    # History availability flags (based on real records, not gap placeholders)
    real = 1 - df['_gap_row']
    grp = real.groupby(df['MINE_ID'])
    df['has_prev_year'] = (grp.shift(1) == 1).astype(int)
    df['has_lag2'] = (grp.shift(2) == 1).astype(int)
    df['feature_year'] = df['CAL_YR'] - 1

    # Remove gap placeholders again — they were only needed for correct shifts
    df = df[df['_gap_row'] == 0].drop(columns=['_gap_row']).reset_index(drop=True)

    feature_cols = get_feature_columns(df)
    logger.info(f"  Total forecast features available: {len(feature_cols)}")
    logger.info("=" * 60)

    return df


def create_forecast_rows(integrated: pd.DataFrame) -> pd.DataFrame:
    """
    Build one forecast row per mine for the year AFTER its last recorded
    year (e.g. last data 2025 -> forecast row CAL_YR 2026).

    The placeholder row carries only static mine attributes; all yearly
    outcome columns are NaN (unknown future). Its feature columns are then
    computed from the mine's real history exactly as for training rows,
    so they use data up to and including the last recorded year only.
    """
    integrated = integrated.sort_values(['MINE_ID', 'CAL_YR'])
    last = integrated.groupby('MINE_ID').tail(1)
    keep = ['MINE_ID', 'CAL_YR'] + [c for c in STATIC_COLUMNS if c in integrated.columns]
    placeholder = last[keep].copy()
    placeholder['CAL_YR'] = placeholder['CAL_YR'] + 1
    placeholder['_forecast_row'] = 1

    combined = pd.concat([integrated.assign(_forecast_row=0), placeholder], ignore_index=True)
    featured = create_all_features(combined)
    forecast = featured[featured['_forecast_row'] == 1].drop(columns=['_forecast_row'])
    return forecast.reset_index(drop=True)


# Engineered trend columns (all computed from lag1 - lag2, i.e. past years)
TREND_FEATURES = [
    'accident_trend', 'accident_rate_trend', 'hours_change', 'employee_change',
    'violation_trend', 'inspection_trend', 'production_change',
]
FLAG_FEATURES = ['accident_increasing', 'violation_increasing', 'has_lag2']
# Mine characteristic that is known before the forecast year.
# current_mine_type / methane_liberation / gas_category are a present-day
# snapshot of the mine registry, so they are excluded (they would leak
# later information into historical training rows).
STATIC_FEATURES = ['mine_type']


def get_feature_columns(df: pd.DataFrame) -> list:
    """
    Return the list of columns to be used as ML features (ALLOW-LIST).

    Only information available BEFORE the forecast year is permitted:
    - lag1_* / lag2_*       : values from the previous one / two years
    - rolling3_*            : statistics over the previous three years
    - trend columns (+_pct) : lag1 - lag2 changes
    - trend flags, has_lag2 : derived from past years
    - mine_type             : static mine characteristic

    Every un-lagged yearly column (accidents, employee hours, production,
    inspections, violations, penalties, hazards, dust, weather, orders ...)
    describes the forecast year itself and is therefore excluded.
    """
    allowed_exact = set(STATIC_FEATURES + FLAG_FEATURES)
    for t in TREND_FEATURES:
        allowed_exact.update({t, f'{t}_pct'})

    feature_cols = []
    for col in df.columns:
        if col.startswith(('lag1_', 'lag2_', 'rolling3_')) or col in allowed_exact:
            feature_cols.append(col)
    return feature_cols
