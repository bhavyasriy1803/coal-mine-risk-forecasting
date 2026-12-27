-- Coal Mine Safety Risk Forecasting System
-- Database Schema
-- SQLite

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

-- Mine-year records (the core analytical unit — one row per mine per year)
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
