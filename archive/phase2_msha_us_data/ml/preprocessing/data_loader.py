"""
Coal Mine Safety Risk Forecasting System
Data Loader Module

Loads MSHA pipe-delimited text files and filters to coal mines.
All MSHA datasets use '|' as delimiter with quoted fields.

Data Sources:
    - Accidents.txt: Accident/injury records (since 2000)
    - MinesProdYearly.txt: Employment/production by mine-year
    - Mines.txt: Mine information (since 1970)
    - Inspections.txt: MSHA inspection records (since 2000)
    - Violations.txt: Violation records (since 2000)
"""

import pandas as pd
import numpy as np
import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Project paths
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW_DATA_DIR = os.path.join(PROJECT_ROOT, 'data', 'raw')
PROCESSED_DATA_DIR = os.path.join(PROJECT_ROOT, 'data', 'processed')


def load_msha_file(filename: str, usecols: list = None, dtype: dict = None) -> pd.DataFrame:
    """
    Load a pipe-delimited MSHA text file.
    
    PSEUDOCODE:
    1. Construct full file path
    2. Read pipe-delimited file with proper encoding
    3. Strip whitespace and quotes from string columns
    4. Log row count and column info
    5. Return DataFrame
    """
    filepath = os.path.join(RAW_DATA_DIR, filename)
    
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"MSHA data file not found: {filepath}")
    
    logger.info(f"Loading {filename}...")
    
    df = pd.read_csv(
        filepath,
        sep='|',
        encoding='latin-1',
        low_memory=False,
        usecols=usecols,
        dtype=dtype,
        on_bad_lines='warn'
    )
    
    # Clean string columns - strip whitespace and quotes
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip().str.strip('"')
    
    logger.info(f"  Loaded {len(df):,} rows, {len(df.columns)} columns from {filename}")
    return df


def load_accidents(coal_only: bool = True) -> pd.DataFrame:
    """
    Load accident/injury data.
    
    Key columns used:
    - MINE_ID: Mine identifier (linkage key)
    - CAL_YR: Calendar year
    - COAL_METAL_IND: 'C' for coal, 'M' for metal/non-metal
    - DEGREE_INJURY_CD: Injury severity code
    - CLASSIFICATION_CD/CLASSIFICATION: Accident category
    - NO_INJURIES: Number of injuries in this event
    - DAYS_LOST: Days away from work
    - DAYS_RESTRICT: Days of restricted activity
    - SCHEDULE_CHARGE: Scheduled charges (for fatalities/permanent disability)
    - SUBUNIT_CD: Mining subunit (underground, surface, etc.)
    """
    cols = [
        'MINE_ID', 'CAL_YR', 'COAL_METAL_IND',
        'DEGREE_INJURY_CD', 'DEGREE_INJURY',
        'CLASSIFICATION_CD', 'CLASSIFICATION',
        'ACCIDENT_TYPE_CD', 'ACCIDENT_TYPE',
        'NO_INJURIES', 'DAYS_LOST', 'DAYS_RESTRICT', 'SCHEDULE_CHARGE',
        'SUBUNIT_CD', 'SUBUNIT',
        'FIPS_STATE_CD',
        'UG_LOCATION_CD', 'UG_MINING_METHOD_CD',
        'NARRATIVE'
    ]
    
    df = load_msha_file('Accidents.txt', usecols=cols)
    
    # Convert year to integer
    df['CAL_YR'] = pd.to_numeric(df['CAL_YR'], errors='coerce')
    
    # Convert numeric columns
    for col in ['NO_INJURIES', 'DAYS_LOST', 'DAYS_RESTRICT', 'SCHEDULE_CHARGE']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    if coal_only:
        df = df[df['COAL_METAL_IND'] == 'C'].copy()
        logger.info(f"  Filtered to coal mines: {len(df):,} rows")
    
    return df


def load_production(coal_only: bool = True) -> pd.DataFrame:
    """
    Load employment/production data (yearly).
    
    Key columns:
    - MINE_ID: Mine identifier
    - CALENDAR_YR: Year
    - ANNUAL_HRS: Total hours worked at mine-subunit
    - ANNUAL_COAL_PROD: Annual coal production (tons)
    - AVG_ANNUAL_EMPL: Average number of employees
    - AVG_EMPLOYEE_HOURS: Average hours per employee
    - SUBUNIT_CD: Mining subunit code
    - C_M_IND: Coal/Metal indicator
    """
    df = load_msha_file('MinesProdYearly.txt')
    
    # Standardize column names for consistency
    df.rename(columns={
        'CALENDAR_YR': 'CAL_YR',
        'CURR_MINE_NM': 'MINE_NAME',
        'C_M_IND': 'COAL_METAL_IND'
    }, inplace=True)
    
    # Convert numeric columns
    df['CAL_YR'] = pd.to_numeric(df['CAL_YR'], errors='coerce')
    for col in ['ANNUAL_HRS', 'ANNUAL_COAL_PROD', 'AVG_ANNUAL_EMPL', 'AVG_EMPLOYEE_HOURS']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    if coal_only:
        df = df[df['COAL_METAL_IND'] == 'C'].copy()
        logger.info(f"  Filtered to coal mines: {len(df):,} rows")
    
    return df


def load_mines() -> pd.DataFrame:
    """
    Load mine information dataset.
    
    Key columns (expected based on MSHA documentation):
    - MINE_ID: Unique mine identifier
    - MINE_NAME: Current mine name
    - MINE_TYPE: Type of mine
    - MINE_STATUS: Active/inactive status
    - STATE: State abbreviation
    - FIPS_CNTY_CD: County code
    - PRIMARY_SIC_CD: Standard Industrial Classification
    - COAL_METAL_IND: Coal or Metal indicator
    """
    df = load_msha_file('Mines.txt')
    
    # Filter to coal mines
    if 'COAL_METAL_IND' in df.columns:
        coal_df = df[df['COAL_METAL_IND'].isin(['C', 'Coal'])].copy()
        logger.info(f"  Filtered to coal mines: {len(coal_df):,} rows")
        return coal_df
    
    return df


def load_inspections(coal_only: bool = True) -> pd.DataFrame:
    """
    Load inspection data.
    
    Key columns (expected):
    - MINE_ID: Mine identifier
    - EVENT_NO: Unique inspection event number
    - INSPECTION_BEGIN_DT / CAL_YR: Inspection date/year
    - COAL_METAL_IND: Coal/Metal indicator
    """
    df = load_msha_file('Inspections.txt')
    
    # Extract year from inspection date if needed
    if 'CAL_YR' not in df.columns:
        for date_col in ['INSPECTION_BEGIN_DT', 'INSP_BEGIN_DT']:
            if date_col in df.columns:
                df['CAL_YR'] = pd.to_datetime(df[date_col], errors='coerce').dt.year
                break
    
    if 'CAL_YR' in df.columns:
        df['CAL_YR'] = pd.to_numeric(df['CAL_YR'], errors='coerce')
    
    if coal_only and 'COAL_METAL_IND' in df.columns:
        df = df[df['COAL_METAL_IND'].isin(['C', 'Coal'])].copy()
        logger.info(f"  Filtered to coal mines: {len(df):,} rows")
    
    return df


def load_violations(coal_only: bool = True) -> pd.DataFrame:
    """
    Load violations data.
    
    Key columns:
    - MINE_ID: Mine identifier
    - VIOLATION_NO: Unique violation number
    - CAL_YR: Year
    - COAL_METAL_IND: Coal/Metal indicator
    - SIG_SUB: Significant & Substantial (S&S) flag
    - PROPOSED_PENALTY: Penalty amount
    """
    # Only load columns we need (file is 1.3GB)
    cols = ['MINE_ID', 'VIOLATION_NO', 'CAL_YR', 'COAL_METAL_IND', 
            'SIG_SUB', 'PROPOSED_PENALTY']
    
    df = load_msha_file('Violations.txt', usecols=cols)
    
    if 'CAL_YR' in df.columns:
        df['CAL_YR'] = pd.to_numeric(df['CAL_YR'], errors='coerce')
    
    if coal_only and 'COAL_METAL_IND' in df.columns:
        df = df[df['COAL_METAL_IND'] == 'C'].copy()
        logger.info(f"  Filtered to coal mines: {len(df):,} rows")
    
    return df


def verify_data_availability() -> dict:
    """
    Check which MSHA data files are available.
    
    Returns dict of filename -> (exists, file_size_mb)
    """
    files = {
        'Accidents.txt': 'Accident/Injury Records',
        'MinesProdYearly.txt': 'Employment/Production (Yearly)',
        'Mines.txt': 'Mine Information',
        'Inspections.txt': 'Inspection Records',
        'Violations.txt': 'Violation Records',
        'AreaSamples.txt': 'Area Samples (Optional)'
    }
    
    status = {}
    for filename, description in files.items():
        filepath = os.path.join(RAW_DATA_DIR, filename)
        exists = os.path.exists(filepath)
        size_mb = os.path.getsize(filepath) / (1024 * 1024) if exists else 0
        status[filename] = {
            'description': description,
            'exists': exists,
            'size_mb': round(size_mb, 1)
        }
        icon = '✅' if exists else '❌'
        logger.info(f"  {icon} {filename}: {description} ({size_mb:.1f} MB)" if exists 
                    else f"  {icon} {filename}: {description} - NOT FOUND")
    
    return status


if __name__ == '__main__':
    print("=" * 60)
    print("MSHA Data Availability Check")
    print("=" * 60)
    status = verify_data_availability()
    
    print("\n" + "=" * 60)
    print("Loading Coal Mine Accidents (sample)...")
    print("=" * 60)
    try:
        accidents = load_accidents(coal_only=True)
        print(f"Columns: {list(accidents.columns)}")
        print(f"Year range: {accidents['CAL_YR'].min()} - {accidents['CAL_YR'].max()}")
        print(f"Unique mines: {accidents['MINE_ID'].nunique()}")
    except Exception as e:
        print(f"Error loading accidents: {e}")
    
    print("\n" + "=" * 60)
    print("Loading Coal Mine Production (sample)...")
    print("=" * 60)
    try:
        production = load_production(coal_only=True)
        print(f"Columns: {list(production.columns)}")
        print(f"Year range: {production['CAL_YR'].min()} - {production['CAL_YR'].max()}")
        print(f"Unique mines: {production['MINE_ID'].nunique()}")
    except Exception as e:
        print(f"Error loading production: {e}")
