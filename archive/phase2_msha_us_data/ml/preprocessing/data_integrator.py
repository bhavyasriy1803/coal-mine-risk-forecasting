"""
Coal Mine Safety Risk Forecasting System
Data Integrator Module

Aggregates individual MSHA records to mine-year level and joins
all datasets into a single integrated analytical dataset.

Integration Strategy:
    1. Filter all datasets to coal mines (COAL_METAL_IND = 'C')
    2. Aggregate accidents to mine-year level (counts, fatalities, severity)
    3. Aggregate production to mine-year level (hours, employees, production)
    4. Aggregate inspections to mine-year level (counts, hours)
    5. Aggregate violations to mine-year level (counts, S&S violations)
    6. Join mine static info (type, state, location)
    7. Merge all on MINE_ID + CAL_YR
"""

import pandas as pd
import numpy as np
import os
import logging

from ml.preprocessing.data_loader import (
    load_accidents, load_production, load_mines,
    load_inspections, load_violations,
    PROCESSED_DATA_DIR
)

logger = logging.getLogger(__name__)


# ----- ACCIDENT CLASSIFICATION MAPPING -----
# Maps MSHA classification codes to hazard categories for analysis
HAZARD_CATEGORY_MAP = {
    'FALL OF ROOF OR BACK': 'ground_roof_failure',
    'FALL OF FACE/RIB/PILLAR/SIDE/HIGHWALL': 'ground_roof_failure',
    'MACHINERY': 'machinery_transport',
    'POWERED HAULAGE': 'machinery_transport',
    'HOISTING': 'machinery_transport',
    'FIRE': 'explosion_gas_fire',
    'EXPLODING VESSELS UNDER PRESSURE': 'explosion_gas_fire',
    'IGNITION OR EXPLOSION OF GAS OR DUST': 'explosion_gas_fire',
    'ELECTRICAL': 'electrical',
    'HANDLING OF MATERIALS': 'handling_materials',
    'SLIP OR FALL OF PERSON': 'slip_fall',
    'HANDTOOLS (NONPOWERED)': 'handtools',
    'HANDTOOLS (POWERED)': 'handtools',
    'INUNDATION': 'water_flooding',
    'OTHER': 'other',
}


def aggregate_accidents_by_mine_year(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate individual accident records to mine-year level.
    
    PSEUDOCODE:
    1. Group accidents by MINE_ID and CAL_YR
    2. For each mine-year, compute:
       - total_accidents: count of accident records
       - total_injuries: sum of NO_INJURIES
       - fatalities: count where DEGREE_INJURY_CD = '01'
       - serious_injuries: count where DEGREE_INJURY_CD in ['02','03','04','05']
       - days_lost: sum of DAYS_LOST
       - days_restricted: sum of DAYS_RESTRICT
       - Hazard category counts (roof_fall, machinery, etc.)
    3. Return mine-year aggregated DataFrame
    """
    logger.info("Aggregating accidents to mine-year level...")
    
    # Drop rows with missing mine_id or year
    df = df.dropna(subset=['MINE_ID', 'CAL_YR']).copy()
    df['CAL_YR'] = df['CAL_YR'].astype(int)
    
    # Create injury severity flags
    # DEGREE_INJURY_CD codes:
    # 01 = Fatality
    # 02 = Permanent Total/Partial Disability
    # 03 = Days Away From Work Only
    # 04 = Days Restricted Activity Only  
    # 05 = Days Away + Restricted Activity
    # 06 = No Days Away, No Restricted Activity
    # 07 = Occupational Illness
    # 08 = Accident Only (no injury)
    # 10 = All Other Cases
    # 11 = Injuries due to Natural Causes
    # 12 = Non-employee Injuries
    
    df['is_fatality'] = (df['DEGREE_INJURY_CD'] == '01').astype(int)
    df['is_serious'] = df['DEGREE_INJURY_CD'].isin(['01', '02', '03', '05']).astype(int)
    
    # Map accident classifications to hazard categories
    df['hazard_category'] = df['CLASSIFICATION'].map(HAZARD_CATEGORY_MAP).fillna('other')
    
    # Base aggregations
    agg = df.groupby(['MINE_ID', 'CAL_YR']).agg(
        total_accidents=('MINE_ID', 'size'),
        total_injuries=('NO_INJURIES', 'sum'),
        fatalities=('is_fatality', 'sum'),
        serious_injuries=('is_serious', 'sum'),
        days_lost=('DAYS_LOST', 'sum'),
        days_restricted=('DAYS_RESTRICT', 'sum'),
    ).reset_index()
    
    # Hazard category counts (pivot)
    hazard_counts = df.groupby(['MINE_ID', 'CAL_YR', 'hazard_category']).size().unstack(
        fill_value=0
    ).reset_index()
    hazard_counts.columns = ['MINE_ID', 'CAL_YR'] + [
        f'hazard_{col}' for col in hazard_counts.columns[2:]
    ]
    
    # Merge hazard counts
    agg = agg.merge(hazard_counts, on=['MINE_ID', 'CAL_YR'], how='left')
    
    logger.info(f"  Accident aggregation: {len(agg):,} mine-year records")
    return agg


def aggregate_production_by_mine_year(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate production/employment data to mine-year level.
    Sums across subunits (underground, surface, mill, etc.)
    
    PSEUDOCODE:
    1. Group by MINE_ID and CAL_YR
    2. Sum ANNUAL_HRS, AVG_ANNUAL_EMPL, ANNUAL_COAL_PROD across subunits
    3. Keep mine name and state from first record
    4. Return aggregated DataFrame
    """
    logger.info("Aggregating production to mine-year level...")
    
    df = df.dropna(subset=['MINE_ID', 'CAL_YR']).copy()
    df['CAL_YR'] = df['CAL_YR'].astype(int)
    
    # Determine mine type from subunit codes
    # SUBUNIT_CD: 1 = Underground, 2 = Surface at UG, 3 = Strip/Open Pit,
    # 4 = Auger, 5 = Culm Bank, 6 = Dredge, 17 = Independent Shops,
    # 30 = Mill/Prep Plant, 99 = Office
    # Note: Codes are integers in this dataset (not zero-padded strings)
    df['SUBUNIT_CD'] = pd.to_numeric(df['SUBUNIT_CD'], errors='coerce')
    
    has_ug = df.groupby(['MINE_ID', 'CAL_YR'])['SUBUNIT_CD'].apply(
        lambda x: 1 in x.values
    ).reset_index().rename(columns={'SUBUNIT_CD': 'has_underground'})
    
    has_surface = df.groupby(['MINE_ID', 'CAL_YR'])['SUBUNIT_CD'].apply(
        lambda x: any(s in x.values for s in [3, 4, 6])
    ).reset_index().rename(columns={'SUBUNIT_CD': 'has_surface'})
    
    # Aggregate numeric columns across all subunits for each mine-year
    agg = df.groupby(['MINE_ID', 'CAL_YR']).agg(
        mine_name=('MINE_NAME', 'first'),
        state=('STATE_ABBR', 'first'),
        total_employee_hours=('ANNUAL_HRS', 'sum'),
        total_employees=('AVG_ANNUAL_EMPL', 'sum'),
        coal_production=('ANNUAL_COAL_PROD', 'sum'),
    ).reset_index()
    
    # Merge mine type flags
    agg = agg.merge(has_ug, on=['MINE_ID', 'CAL_YR'], how='left')
    agg = agg.merge(has_surface, on=['MINE_ID', 'CAL_YR'], how='left')
    
    # Derive mine_type
    agg['mine_type'] = 'Unknown'
    agg.loc[agg['has_underground'] & ~agg['has_surface'], 'mine_type'] = 'Underground'
    agg.loc[~agg['has_underground'] & agg['has_surface'], 'mine_type'] = 'Surface'
    agg.loc[agg['has_underground'] & agg['has_surface'], 'mine_type'] = 'Both'
    
    agg.drop(columns=['has_underground', 'has_surface'], inplace=True)
    
    logger.info(f"  Production aggregation: {len(agg):,} mine-year records")
    return agg


def aggregate_inspections_by_mine_year(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate inspections to mine-year level.
    
    PSEUDOCODE:
    1. Extract year from inspection date if not present
    2. Group by MINE_ID and CAL_YR
    3. Count total inspections, sum inspection hours
    4. Return aggregated DataFrame
    """
    logger.info("Aggregating inspections to mine-year level...")
    
    df = df.dropna(subset=['MINE_ID']).copy()
    
    if 'CAL_YR' in df.columns:
        df['CAL_YR'] = pd.to_numeric(df['CAL_YR'], errors='coerce')
    elif 'INSPECTION_BEGIN_DT' in df.columns:
        df['CAL_YR'] = pd.to_datetime(df['INSPECTION_BEGIN_DT'], errors='coerce').dt.year
    
    df = df.dropna(subset=['CAL_YR']).copy()
    df['CAL_YR'] = df['CAL_YR'].astype(int)
    
    # Convert inspection hours
    hours_col = 'SUM(TOTAL_INSP_HOURS)'
    if hours_col in df.columns:
        df[hours_col] = pd.to_numeric(df[hours_col], errors='coerce')
    
    agg_dict = {
        'EVENT_NO': 'nunique',  # Count unique inspections
    }
    if hours_col in df.columns:
        agg_dict[hours_col] = 'sum'
    
    agg = df.groupby(['MINE_ID', 'CAL_YR']).agg(**{
        'total_inspections': ('EVENT_NO', 'nunique'),
        **({'inspection_hours': (hours_col, 'sum')} if hours_col in df.columns else {})
    }).reset_index()
    
    logger.info(f"  Inspection aggregation: {len(agg):,} mine-year records")
    return agg


def aggregate_violations_by_mine_year(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate violations to mine-year level.
    
    PSEUDOCODE:
    1. Group by MINE_ID and CAL_YR
    2. Count total violations
    3. Count S&S (Significant & Substantial) violations
    4. Sum proposed penalties
    5. Return aggregated DataFrame
    """
    logger.info("Aggregating violations to mine-year level...")
    
    df = df.dropna(subset=['MINE_ID']).copy()
    
    if 'CAL_YR' in df.columns:
        df['CAL_YR'] = pd.to_numeric(df['CAL_YR'], errors='coerce')
    elif 'VIOLATION_OCCUR_DT' in df.columns:
        df['CAL_YR'] = pd.to_datetime(df['VIOLATION_OCCUR_DT'], errors='coerce').dt.year
    
    df = df.dropna(subset=['CAL_YR']).copy()
    df['CAL_YR'] = df['CAL_YR'].astype(int)
    
    # S&S flag
    df['is_ss'] = (df['SIG_SUB'].str.strip().str.upper() == 'Y').astype(int) if 'SIG_SUB' in df.columns else 0
    
    # Proposed penalty - already numeric after data_loader strips quotes
    if 'PROPOSED_PENALTY' in df.columns:
        df['PROPOSED_PENALTY'] = pd.to_numeric(df['PROPOSED_PENALTY'], errors='coerce')
    
    agg_dict = {
        'total_violations': ('VIOLATION_NO', 'nunique'),
        'ss_violations': ('is_ss', 'sum'),
    }
    if 'PROPOSED_PENALTY' in df.columns:
        agg_dict['total_penalties'] = ('PROPOSED_PENALTY', 'sum')
    
    agg = df.groupby(['MINE_ID', 'CAL_YR']).agg(**agg_dict).reset_index()
    
    logger.info(f"  Violation aggregation: {len(agg):,} mine-year records")
    return agg


def get_mine_static_info(mines_df: pd.DataFrame) -> pd.DataFrame:
    """
    Extract static mine information.
    
    Fields:
    - MINE_ID, mine_name, state, county, mine_type, mine_status
    - latitude, longitude
    - gas_category, methane_liberation
    """
    logger.info("Extracting static mine info...")
    
    cols_to_keep = {
        'MINE_ID': 'MINE_ID',
        'CURRENT_MINE_NAME': 'mine_name_static',
        'CURRENT_MINE_TYPE': 'current_mine_type',
        'CURRENT_MINE_STATUS': 'mine_status',
        'STATE': 'state_static',
        'FIPS_CNTY_NM': 'county',
        'LATITUDE': 'latitude',
        'LONGITUDE': 'longitude',
        'MINE_GAS_CATEGORY_CD': 'gas_category',
        'METHANE_LIBERATION': 'methane_liberation',
        'NO_EMPLOYEES': 'current_employees',
    }
    
    available_cols = {k: v for k, v in cols_to_keep.items() if k in mines_df.columns}
    result = mines_df[list(available_cols.keys())].copy()
    result.rename(columns=available_cols, inplace=True)
    
    # Convert coordinates
    for col in ['latitude', 'longitude']:
        if col in result.columns:
            result[col] = pd.to_numeric(result[col], errors='coerce')
    
    logger.info(f"  Static mine info: {len(result):,} mines")
    return result


def create_integrated_dataset(
    year_min: int = 2000,
    year_max: int = 2025,
    min_employee_hours: int = 2000
) -> pd.DataFrame:
    """
    Create the complete integrated mine-year dataset.
    
    PSEUDOCODE:
    1. Load all 5 MSHA datasets (coal only)
    2. Aggregate each to mine-year level
    3. Start with production as base (defines active mine-years)
    4. Left-join accident aggregates
    5. Left-join inspection aggregates
    6. Left-join violation aggregates
    7. Left-join static mine info
    8. Fill missing counts with 0 (mine-year with no accidents = 0 accidents)
    9. Filter to valid year range
    10. Filter to mines with minimum employee hours (removes very small operations)
    11. Save to processed directory
    
    Args:
        year_min: Start year (inclusive)
        year_max: End year (inclusive)
        min_employee_hours: Minimum total employee hours to include a mine-year
    
    Returns:
        Integrated DataFrame with one row per mine-year
    """
    logger.info("=" * 60)
    logger.info("CREATING INTEGRATED MINE-YEAR DATASET")
    logger.info("=" * 60)
    
    # Step 1: Load and aggregate all datasets
    accidents_raw = load_accidents(coal_only=True)
    production_raw = load_production(coal_only=True)
    
    acc_agg = aggregate_accidents_by_mine_year(accidents_raw)
    prod_agg = aggregate_production_by_mine_year(production_raw)
    
    # Try loading optional datasets
    try:
        inspections_raw = load_inspections(coal_only=True)
        insp_agg = aggregate_inspections_by_mine_year(inspections_raw)
        has_inspections = True
    except Exception as e:
        logger.warning(f"Could not load inspections: {e}")
        has_inspections = False
    
    try:
        violations_raw = load_violations(coal_only=True)
        viol_agg = aggregate_violations_by_mine_year(violations_raw)
        has_violations = True
    except Exception as e:
        logger.warning(f"Could not load violations: {e}")
        has_violations = False
    
    try:
        mines_raw = load_mines()
        mine_info = get_mine_static_info(mines_raw)
        has_mine_info = True
    except Exception as e:
        logger.warning(f"Could not load mines: {e}")
        has_mine_info = False
    
    # Step 2: Start with production as base
    # Production defines which mines were active in which years
    logger.info("Merging datasets...")
    
    integrated = prod_agg.copy()
    
    # Filter year range
    integrated = integrated[
        (integrated['CAL_YR'] >= year_min) & 
        (integrated['CAL_YR'] <= year_max)
    ].copy()
    
    # Step 3: Merge accidents (left join - mine-years with no accidents get 0s)
    integrated = integrated.merge(
        acc_agg, on=['MINE_ID', 'CAL_YR'], how='left'
    )
    
    # Fill missing accident counts with 0 (no accidents recorded = 0 accidents)
    accident_fill_cols = [
        'total_accidents', 'total_injuries', 'fatalities', 
        'serious_injuries', 'days_lost', 'days_restricted'
    ]
    hazard_cols = [c for c in integrated.columns if c.startswith('hazard_')]
    for col in accident_fill_cols + hazard_cols:
        if col in integrated.columns:
            integrated[col] = integrated[col].fillna(0).astype(int)
    
    # Step 4: Merge inspections
    if has_inspections:
        integrated = integrated.merge(
            insp_agg, on=['MINE_ID', 'CAL_YR'], how='left'
        )
        for col in ['total_inspections', 'inspection_hours']:
            if col in integrated.columns:
                integrated[col] = integrated[col].fillna(0)
    
    # Step 5: Merge violations
    if has_violations:
        integrated = integrated.merge(
            viol_agg, on=['MINE_ID', 'CAL_YR'], how='left'
        )
        for col in ['total_violations', 'ss_violations', 'total_penalties']:
            if col in integrated.columns:
                integrated[col] = integrated[col].fillna(0)
    
    # Step 6: Merge static mine info
    if has_mine_info:
        integrated = integrated.merge(
            mine_info, on='MINE_ID', how='left'
        )
    
    # Step 7: Filter to mines with meaningful employment
    before_filter = len(integrated)
    integrated = integrated[integrated['total_employee_hours'] >= min_employee_hours].copy()
    logger.info(f"  Filtered by min hours ({min_employee_hours:,}): {before_filter:,} → {len(integrated):,} rows")
    
    # Step 8: Calculate accident rate (MSHA standard: per 200,000 employee hours)
    integrated['accident_rate'] = np.where(
        integrated['total_employee_hours'] > 0,
        (integrated['total_accidents'] * 200000) / integrated['total_employee_hours'],
        0
    )
    
    integrated['fatality_rate'] = np.where(
        integrated['total_employee_hours'] > 0,
        (integrated['fatalities'] * 200000) / integrated['total_employee_hours'],
        0
    )
    
    # Sort
    integrated = integrated.sort_values(['MINE_ID', 'CAL_YR']).reset_index(drop=True)
    
    # Summary
    logger.info("=" * 60)
    logger.info("INTEGRATION COMPLETE")
    logger.info(f"  Total mine-year records: {len(integrated):,}")
    logger.info(f"  Unique mines: {integrated['MINE_ID'].nunique():,}")
    logger.info(f"  Year range: {integrated['CAL_YR'].min()} - {integrated['CAL_YR'].max()}")
    logger.info(f"  Columns: {len(integrated.columns)}")
    logger.info(f"  Column names: {list(integrated.columns)}")
    logger.info("=" * 60)
    
    # Save
    os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)
    output_path = os.path.join(PROCESSED_DATA_DIR, 'integrated_mine_year.csv')
    integrated.to_csv(output_path, index=False)
    logger.info(f"  Saved to: {output_path}")
    
    return integrated


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    df = create_integrated_dataset(year_min=2000, year_max=2025, min_employee_hours=2000)
    print(f"\nDataset shape: {df.shape}")
    print(f"\nFirst 5 rows:")
    print(df.head())
    print(f"\nData types:")
    print(df.dtypes)
    print(f"\nBasic statistics:")
    print(df[['total_accidents', 'fatalities', 'total_employee_hours', 'accident_rate']].describe())
