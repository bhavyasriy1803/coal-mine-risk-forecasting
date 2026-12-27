"""
ML Pipeline Configuration

Central configuration for the coal mine safety risk forecasting pipeline.
All tunable parameters are defined here so that training, evaluation, and
inference use the same settings.
"""

import os

# Paths (relative to project root)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_DIR = os.path.join(PROJECT_ROOT, 'data', 'raw')
PROCESSED_DATA_DIR = os.path.join(PROJECT_ROOT, 'data', 'processed')
MODELS_DIR = os.path.join(PROJECT_ROOT, 'models')
EVALUATION_DIR = os.path.join(MODELS_DIR, 'evaluation')

# Dataset files
INTEGRATED_CSV = os.path.join(PROCESSED_DATA_DIR, 'integrated_mine_year.csv')
FEATURED_CSV = os.path.join(PROCESSED_DATA_DIR, 'featured_mine_year.csv')

# Data filtering
YEAR_MIN = 2000
YEAR_MAX = 2025
MIN_EMPLOYEE_HOURS = 2000

# Temporal split
TRAIN_START_YEAR = 2003   # Need 2+ years of lag history from 2000
TRAIN_END_YEAR = 2020
TEST_START_YEAR = 2021
TEST_END_YEAR = 2024

# Random seed for reproducibility
RANDOM_SEED = 42

# Risk label mapping
LABEL_MAP = {0: 'Low', 1: 'Medium', 2: 'High'}
LABEL_NAMES = ['Low', 'Medium', 'High']

# Model names
MODEL_NAMES = ['logistic_regression', 'random_forest', 'xgboost']
DEFAULT_MODEL = 'random_forest'
