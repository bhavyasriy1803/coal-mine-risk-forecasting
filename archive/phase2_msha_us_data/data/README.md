# 📊 Data Directory — Coal Mine Safety Risk Forecasting

> **Quick Summary**: This project uses public datasets from the [U.S. Mine Safety and Health Administration (MSHA)](https://www.msha.gov/) to forecast safety risks at coal mines. Below is a complete guide to every data file in this project.

---

## 📁 Directory Structure

```
data/
├── raw/                    ← Original MSHA datasets (pipe-delimited .txt files)
├── samples/                ← Clean CSV samples (200 rows each) for easy viewing
├── processed/              ← Integrated & feature-engineered datasets (ML-ready)
└── external/               ← (Reserved for external data sources)
```

---

## 1️⃣  Raw Data (`data/raw/`)

All raw files are downloaded from the [MSHA Open Data Portal](https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp). They are **pipe-delimited (`|`) text files** with quoted fields and `latin-1` encoding.

| # | File | Records | Size | Description |
|---|------|--------:|-----:|-------------|
| 1 | `Accidents.txt` | ~274,000 | 218 MB | Every accident & injury reported at US mines (since 2000) |
| 2 | `Mines.txt` | ~92,000 | 38 MB | Mine registry — location, type, status, operator info |
| 3 | `MinesProdYearly.txt` | ~659,000 | 57 MB | Annual employment hours, coal production, employees per mine |
| 4 | `Inspections.txt` | ~1,157,000 | 331 MB | MSHA inspection events — dates, hours, types |
| 5 | `Violations.txt` | ~3,098,000 | 1.3 GB | Safety violations — severity, penalties, S&S flags |
| 6 | `CoalDustSamples.txt` | ~3,022,000 | 1.0 GB | Respirable coal dust concentration measurements |
| 7 | `AreaSamples.txt` | ~8,700 | 2.3 MB | Area air quality samples (contaminants) |
| 8 | `107(a)OrdersIssued.csv` | ~3,900 | 595 KB | Imminent danger closure orders (Section 107(a)) |

### Key Columns in Each Raw File

<details>
<summary><b>Accidents.txt</b> — Accident/Injury Records</summary>

| Column | Description |
|--------|-------------|
| `MINE_ID` | Unique mine identifier (linkage key) |
| `CAL_YR` | Calendar year of accident |
| `COAL_METAL_IND` | `C` = Coal mine, `M` = Metal/Non-metal mine |
| `DEGREE_INJURY_CD` | Injury severity: `01` = Fatality, `02` = Permanent disability, `03`–`05` = Days lost/restricted |
| `CLASSIFICATION` | Accident type (Fall of Roof, Machinery, Explosion, etc.) |
| `NO_INJURIES` | Number of people injured |
| `DAYS_LOST` | Days away from work |
| `DAYS_RESTRICT` | Days of restricted activity |
| `NARRATIVE` | Free-text description of the accident |
| `SUBUNIT_CD` | Mine subunit (underground, surface, etc.) |

</details>

<details>
<summary><b>Mines.txt</b> — Mine Information Registry</summary>

| Column | Description |
|--------|-------------|
| `MINE_ID` | Unique mine identifier |
| `CURRENT_MINE_NAME` | Mine name |
| `COAL_METAL_IND` | `C` = Coal, `M` = Metal/Non-metal |
| `CURRENT_MINE_TYPE` | Underground / Surface |
| `CURRENT_MINE_STATUS` | Active / Intermittent / Abandoned |
| `STATE` | State abbreviation |
| `FIPS_CNTY_NM` | County name |
| `LATITUDE` / `LONGITUDE` | Geographic coordinates |
| `MINE_GAS_CATEGORY_CD` | Methane gas category |
| `NO_EMPLOYEES` | Current employee count |

</details>

<details>
<summary><b>MinesProdYearly.txt</b> — Annual Production & Employment</summary>

| Column | Description |
|--------|-------------|
| `MINE_ID` | Mine identifier |
| `CALENDAR_YR` | Year |
| `ANNUAL_HRS` | Total hours worked at mine-subunit |
| `ANNUAL_COAL_PROD` | Annual coal production (tons) |
| `AVG_ANNUAL_EMPL` | Average number of employees |
| `AVG_EMPLOYEE_HOURS` | Average hours per employee |
| `SUBUNIT_CD` | Subunit code (1=Underground, 3=Surface, etc.) |
| `C_M_IND` | Coal/Metal indicator |

</details>

<details>
<summary><b>Inspections.txt</b> — MSHA Inspection Records</summary>

| Column | Description |
|--------|-------------|
| `EVENT_NO` | Unique inspection event number |
| `MINE_ID` | Mine identifier |
| `INSPECTION_BEGIN_DT` | Inspection start date |
| `CAL_YR` | Calendar year |
| `ACTIVITY` | Type of inspection (Regular, Spot, etc.) |
| `SUM(TOTAL_INSP_HOURS)` | Total inspection hours |
| `COAL_METAL_IND` | Coal/Metal indicator |

</details>

<details>
<summary><b>Violations.txt</b> — Safety Violation Records</summary>

| Column | Description |
|--------|-------------|
| `VIOLATION_NO` | Unique violation number |
| `MINE_ID` | Mine identifier |
| `CAL_YR` | Calendar year |
| `SIG_SUB` | Significant & Substantial flag (`Y`/`N`) |
| `PROPOSED_PENALTY` | Dollar amount of proposed penalty |
| `NEGLIGENCE` | Level of negligence (Low/Moderate/High/Reckless) |
| `LIKELIHOOD` | Likelihood of injury |
| `COAL_METAL_IND` | Coal/Metal indicator |

</details>

<details>
<summary><b>CoalDustSamples.txt</b> — Respirable Dust Measurements</summary>

| Column | Description |
|--------|-------------|
| `MINE_ID` | Mine identifier |
| `SMP_TAKEN_DT` | Date sample was taken |
| `CONC` | Dust concentration (mg/m³) |
| `SMP_TYPE_CD_DESC` | Sample type |
| `OCC_CD_DESC` | Occupation sampled |
| `SMP_TIME` | Sampling duration (minutes) |

</details>

<details>
<summary><b>AreaSamples.txt</b> — Area Air Quality Samples</summary>

| Column | Description |
|--------|-------------|
| `MINE_ID` | Mine identifier |
| `SAMPLE_DATE` | Date of sample |
| `CONTAMINANT_CD_DESC` | Contaminant measured |
| `CONCENTRATION` | Measured concentration |
| `LOCATION_CD_DESC` | Sampling location |

</details>

<details>
<summary><b>107(a)OrdersIssued.csv</b> — Imminent Danger Orders</summary>

| Column | Description |
|--------|-------------|
| `COAL_METAL_IND` | Coal/Metal indicator |
| `MINE_ID` | Mine identifier |
| `MINE_NAME` | Mine name |
| `OPERATOR_NAME` | Operator name |
| `STATE` | State |
| `ISSUED_DT` | Date order was issued |
| `TERMINATED_DT` | Date order was terminated |

</details>

---

## 2️⃣  Sample Data (`data/samples/`)

Clean, small **CSV files** (200 rows each) extracted from the raw data — perfect for quick viewing in Excel, VS Code, or any spreadsheet app. **No need to open the huge raw files.**

| Sample File | Source | Filter |
|-------------|--------|--------|
| `accidents_sample.csv` | Accidents.txt | All mines |
| `accidents_coal_sample.csv` | Accidents.txt | **Coal mines only** |
| `mines_sample.csv` | Mines.txt | All mines |
| `mines_coal_sample.csv` | Mines.txt | **Coal mines only** |
| `production_sample.csv` | MinesProdYearly.txt | All mines |
| `production_coal_sample.csv` | MinesProdYearly.txt | **Coal mines only** |
| `inspections_sample.csv` | Inspections.txt | All mines |
| `inspections_coal_sample.csv` | Inspections.txt | **Coal mines only** |
| `violations_sample.csv` | Violations.txt | All mines |
| `violations_coal_sample.csv` | Violations.txt | **Coal mines only** |
| `area_samples_sample.csv` | AreaSamples.txt | All |
| `coal_dust_samples_sample.csv` | CoalDustSamples.txt | All |
| `orders_issued_sample.csv` | 107(a)OrdersIssued.csv | All |
| `weather_data.csv` | weather_grid_cache.csv | Full dataset (8 grid cells × 25 years) |

> 💡 **To regenerate samples**, run: `python scripts/generate_data_samples.py`

---

## 3️⃣  Processed Data (`data/processed/`)

Machine-learning-ready datasets produced by the data pipeline.

| File | Rows | Size | Description |
|------|-----:|-----:|-------------|
| `integrated_mine_year.csv` | ~52,000 | 11 MB | One row per mine per year — all raw datasets merged |
| `integrated_mine_year_v2.csv` | ~52,000 | 11 MB | Same as above (backup copy) |
| `featured_mine_year.csv` | ~52,000 | 24 MB | Integrated data + engineered features + risk labels |
| `weather_grid_cache.csv` | 200 | 16 KB | Cached weather data for 8 geographic grid cells (2000–2024) |

### How Processed Data Is Created

```
Raw .txt files (pipe-delimited)
       │
       ▼
┌──────────────────────────┐
│   ml/preprocessing/      │
│   data_loader.py         │  Reads pipe-delimited files, filters to coal mines
│   data_integrator.py     │  Aggregates to mine-year level, merges all sources
└──────────────────────────┘
       │
       ▼
  integrated_mine_year.csv    (one row per mine per year)
       │
       ▼
┌──────────────────────────┐
│   ml/features/           │
│   temporal_features.py   │  Lag features, rolling averages, trends
│   target_construction.py │  Risk labels (LOW / MEDIUM / HIGH)
└──────────────────────────┘
       │
       ▼
  featured_mine_year.csv      (ML-ready with 100+ features)
```

### Key Columns in `integrated_mine_year.csv`

| Category | Columns |
|----------|---------|
| **Identity** | `MINE_ID`, `CAL_YR`, `mine_name`, `state` |
| **Production** | `total_employee_hours`, `total_employees`, `coal_production`, `mine_type` |
| **Accidents** | `total_accidents`, `total_injuries`, `fatalities`, `serious_injuries`, `days_lost` |
| **Hazard Categories** | `hazard_ground_roof_failure`, `hazard_machinery_transport`, `hazard_explosion_gas_fire`, etc. |
| **Inspections** | `total_inspections`, `inspection_hours` |
| **Violations** | `total_violations`, `ss_violations`, `total_penalties` |
| **Dust** | `dust_samples_count`, `avg_dust_concentration`, `dust_exceedance_rate` |
| **Closure Orders** | `imminent_danger_orders`, `total_closure_days` |
| **Weather** | `avg_temp_max`, `avg_temp_min`, `total_precipitation_mm`, `total_snowfall_cm`, `max_wind_speed`, `freeze_thaw_cycles` |
| **Mine Info** | `latitude`, `longitude`, `county`, `gas_category`, `mine_status` |
| **Derived Rates** | `accident_rate`, `fatality_rate` (per 200,000 employee hours) |

---

## 4️⃣  Data Source

All mine safety data is sourced from:

> **U.S. Department of Labor — Mine Safety and Health Administration (MSHA)**  
> 📎 https://arlweb.msha.gov/OpenGovernmentData/OGIMSHA.asp  
> Public domain data, updated regularly.

Weather data is sourced from the **Open-Meteo Historical Weather API**, cached locally by geographic grid cells corresponding to major coal mining regions.

---

## 5️⃣  Year Range & Scope

| Parameter | Value |
|-----------|-------|
| **Year range** | 2000 – 2025 |
| **Mine type** | Coal mines only (`COAL_METAL_IND = 'C'`) |
| **Minimum activity** | ≥ 2,000 total employee hours/year |
| **Granularity** | One record per mine per year |
| **Training period** | 2003 – 2020 |
| **Testing period** | 2021 – 2024 |
