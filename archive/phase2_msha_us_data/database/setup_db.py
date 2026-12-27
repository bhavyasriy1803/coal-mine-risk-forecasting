"""
Coal Mine Safety Risk Forecasting System
Database Setup Module

Creates SQLite database and seeds it with processed data.
"""

import sqlite3
import pandas as pd
import os
import logging

logger = logging.getLogger(__name__)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(PROJECT_ROOT, 'database', 'coal_mine_safety.db')
PROCESSED_DIR = os.path.join(PROJECT_ROOT, 'data', 'processed')


SCHEMA_SQL = """
-- Mine information (static attributes)
CREATE TABLE IF NOT EXISTS mines (
    mine_id INTEGER PRIMARY KEY,
    mine_name TEXT,
    state TEXT,
    county TEXT,
    mine_type TEXT,
    mine_status TEXT,
    latitude REAL,
    longitude REAL,
    methane_liberation REAL,
    current_employees INTEGER
);

-- Mine-year records (the core analytical unit)
CREATE TABLE IF NOT EXISTS mine_years (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mine_id INTEGER NOT NULL,
    cal_yr INTEGER NOT NULL,
    mine_name TEXT,
    state TEXT,
    mine_type TEXT,
    total_employee_hours INTEGER,
    total_employees INTEGER,
    coal_production REAL,
    total_accidents INTEGER DEFAULT 0,
    total_injuries INTEGER DEFAULT 0,
    fatalities INTEGER DEFAULT 0,
    serious_injuries INTEGER DEFAULT 0,
    days_lost INTEGER DEFAULT 0,
    days_restricted INTEGER DEFAULT 0,
    hazard_electrical INTEGER DEFAULT 0,
    hazard_explosion_gas_fire INTEGER DEFAULT 0,
    hazard_ground_roof_failure INTEGER DEFAULT 0,
    hazard_handling_materials INTEGER DEFAULT 0,
    hazard_handtools INTEGER DEFAULT 0,
    hazard_machinery_transport INTEGER DEFAULT 0,
    hazard_other INTEGER DEFAULT 0,
    hazard_slip_fall INTEGER DEFAULT 0,
    hazard_water_flooding INTEGER DEFAULT 0,
    total_inspections REAL DEFAULT 0,
    inspection_hours REAL DEFAULT 0,
    total_violations REAL DEFAULT 0,
    ss_violations REAL DEFAULT 0,
    total_penalties REAL DEFAULT 0,
    accident_rate REAL DEFAULT 0,
    fatality_rate REAL DEFAULT 0,
    risk_label TEXT,
    UNIQUE(mine_id, cal_yr),
    FOREIGN KEY (mine_id) REFERENCES mines(mine_id)
);

-- Model performance metrics
CREATE TABLE IF NOT EXISTS model_metrics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    model_name TEXT NOT NULL,
    metric_name TEXT NOT NULL,
    metric_value REAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Prediction log
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mine_id INTEGER,
    cal_yr INTEGER,
    model_name TEXT,
    predicted_risk TEXT,
    probability_low REAL,
    probability_medium REAL,
    probability_high REAL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for fast lookups
CREATE INDEX IF NOT EXISTS idx_mine_years_mine_id ON mine_years(mine_id);
CREATE INDEX IF NOT EXISTS idx_mine_years_cal_yr ON mine_years(cal_yr);
CREATE INDEX IF NOT EXISTS idx_mine_years_state ON mine_years(state);
CREATE INDEX IF NOT EXISTS idx_mine_years_risk ON mine_years(risk_label);
CREATE INDEX IF NOT EXISTS idx_mines_state ON mines(state);
"""


def create_database():
    """Create database tables."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA_SQL)
    conn.commit()
    conn.close()
    logger.info(f"Database created at {DB_PATH}")


def seed_mine_years(conn, df: pd.DataFrame):
    """Insert mine-year records."""
    cols = [
        'MINE_ID', 'CAL_YR', 'mine_name', 'state', 'mine_type',
        'total_employee_hours', 'total_employees', 'coal_production',
        'total_accidents', 'total_injuries', 'fatalities', 'serious_injuries',
        'days_lost', 'days_restricted',
        'hazard_electrical', 'hazard_explosion_gas_fire', 'hazard_ground_roof_failure',
        'hazard_handling_materials', 'hazard_handtools', 'hazard_machinery_transport',
        'hazard_other', 'hazard_slip_fall', 'hazard_water_flooding',
        'total_inspections', 'inspection_hours',
        'total_violations', 'ss_violations', 'total_penalties',
        'accident_rate', 'fatality_rate',
    ]
    
    available_cols = [c for c in cols if c in df.columns]
    insert_df = df[available_cols].copy()
    insert_df.columns = [c.lower() for c in insert_df.columns]
    
    # Add risk label if present
    if 'risk_label' in df.columns:
        insert_df['risk_label'] = df['risk_label'].values
    
    insert_df.to_sql('mine_years', conn, if_exists='replace', index=False)
    logger.info(f"  Inserted {len(insert_df):,} mine-year records")


def seed_mines(conn, df: pd.DataFrame):
    """Insert unique mine records."""
    mine_cols = {
        'MINE_ID': 'mine_id',
        'mine_name_static': 'mine_name',
        'state_static': 'state',
        'county': 'county',
        'current_mine_type': 'mine_type',
        'mine_status': 'mine_status',
        'latitude': 'latitude',
        'longitude': 'longitude',
        'methane_liberation': 'methane_liberation',
        'current_employees': 'current_employees',
    }
    
    available = {k: v for k, v in mine_cols.items() if k in df.columns}
    mines = df[list(available.keys())].drop_duplicates(subset=['MINE_ID']).copy()
    mines.rename(columns=available, inplace=True)
    
    mines.to_sql('mines', conn, if_exists='replace', index=False)
    logger.info(f"  Inserted {len(mines):,} mine records")


def seed_model_metrics(conn):
    """Insert model evaluation metrics from saved results."""
    import json
    eval_dir = os.path.join(PROJECT_ROOT, 'models', 'evaluation')
    
    if not os.path.exists(eval_dir):
        logger.warning("No evaluation directory found")
        return
    
    records = []
    for fname in os.listdir(eval_dir):
        if fname.endswith('_metrics.json'):
            with open(os.path.join(eval_dir, fname)) as f:
                metrics = json.load(f)
            
            model_name = metrics.get('model_name', fname.replace('_metrics.json', ''))
            for key in ['accuracy', 'precision_macro', 'recall_macro', 'f1_macro',
                        'roc_auc_macro', 'precision_weighted', 'recall_weighted', 
                        'f1_weighted',
                        'precision_Low', 'recall_Low', 'f1_Low',
                        'precision_Medium', 'recall_Medium', 'f1_Medium',
                        'precision_High', 'recall_High', 'f1_High']:
                val = metrics.get(key)
                if val is not None:
                    records.append({
                        'model_name': model_name,
                        'metric_name': key,
                        'metric_value': float(val)
                    })
    
    if records:
        pd.DataFrame(records).to_sql('model_metrics', conn, if_exists='replace', index=False)
        logger.info(f"  Inserted {len(records)} model metric records")


def seed_database():
    """Full database seeding from processed data."""
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logger.info("Seeding database...")
    
    create_database()
    
    # Load integrated data
    integrated_path = os.path.join(PROCESSED_DIR, 'integrated_mine_year.csv')
    featured_path = os.path.join(PROCESSED_DIR, 'featured_mine_year.csv')
    
    if os.path.exists(featured_path):
        df = pd.read_csv(featured_path)
        logger.info(f"Loaded featured dataset: {df.shape}")
    elif os.path.exists(integrated_path):
        df = pd.read_csv(integrated_path)
        logger.info(f"Loaded integrated dataset: {df.shape}")
    else:
        raise FileNotFoundError("No processed data found")
    
    conn = sqlite3.connect(DB_PATH)
    
    seed_mines(conn, df)
    seed_mine_years(conn, df)
    seed_model_metrics(conn)
    
    conn.commit()
    conn.close()
    
    logger.info(f"Database seeded successfully at {DB_PATH}")
    logger.info(f"Database size: {os.path.getsize(DB_PATH) / (1024*1024):.1f} MB")


if __name__ == '__main__':
    seed_database()
