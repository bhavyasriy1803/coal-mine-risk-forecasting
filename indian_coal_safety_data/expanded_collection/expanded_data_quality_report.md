# Expanded Indian Coal Mine Safety Data — Quality Report

**Generated:** 2026-10-24
**Project:** MineSight — Explainable AI-Based Coal Mine Safety Risk Assessment and Forecasting System

---

## 1. Summary of Data Collection

### Sources Actually Accessed

| Source | URL | Status |
|--------|-----|--------|
| **MoC Annual Reports** (17 years: 2009-10 to 2025-26) | coal.gov.in/public-information/reports/annual-reports | ✅ All safety chapters downloaded |
| **MoC Safety Statistics page** | coal.gov.in/safety-coal-mines/safety-staistics | ✅ HTML tables extracted (NLCIL data) |
| **DGMS SANKET 2024** | dgms.gov.in | ✅ Deep extraction (already downloaded) |
| **Coal Mine Star Rating Portal** (7 years: 2018-19 to 2024-25) | starrating.coal.gov.in/result.php | ✅ All PDF results downloaded |
| **DGMS Annual Reports page** | dgms.gov.in/UserView/index?mid=1651 | ⚠️ No individual annual report PDFs accessible; page shows legislation only |
| **MoC Accident Portal** | coal.gov.in/safety-coal-mines/accident-portal | ⚠️ Dynamic JS page; browser automation unavailable |

### Documents Downloaded

| Category | Count | Total Size | Description |
|----------|-------|------------|-------------|
| MoC Safety Chapters | 34 PDFs | ~48 MB | Ch 8 (Safety in Coal Mines) from 17 annual reports (2 PDFs per year: English + Hindi or Part 1 + Part 2) |
| Star Rating Results | 8 PDFs | ~20 MB | Mine-level star rating results for 2018-19 through 2024-25, plus overall 2024-25 |
| DGMS SANKET 2024 | 1 PDF | 2.3 MB | Already in parent folder — deep-extracted |
| **Total downloaded** | **42 new files** | **~68 MB** | |

### Tables Extracted

| Source | Safety-relevant tables | Method |
|--------|----------------------|--------|
| MoC Annual Reports | 177 | pdfplumber (Python) |
| DGMS SANKET 2024 | 5 | pdfplumber |
| Star Rating PDFs | ~50+ | pdfplumber |
| MoC Safety Statistics HTML | 2 | Manual from HTML source |
| **Total extracted CSV files** | **489** | |

---

## 2. Expanded Dataset Overview

### `expanded_indian_safety_data.csv`

| Metric | Value |
|--------|-------|
| **Total records** | **137** |
| **Columns** | 19 |
| **Year range** | 2007–2024 (17 years, gap at 2012) |
| **Distinct entities** | 14 |
| **Records with accident data** | 136 (99.3%) |
| **Records with fatality rates** | 73 (53.3%) |

### Records by Aggregation Level

| Level | Records | Entities | Description |
|-------|---------|----------|-------------|
| **Subsidiary** | 96 | BCCL, CCL, ECL, MCL, NCL, NEC, SECL, WCL | CIL subsidiary-level annual accident data |
| **Company** | 30 | CIL, SCCL, NLC/NLCIL | Company-level annual accident data |
| **National** | 11 | All Mines India | National all-mines (coal + non-coal) |

### Entities Covered

| Entity | Records | Years | Type |
|--------|---------|-------|------|
| BCCL (Bharat Coking Coal Ltd) | 12 | 2007–2024 | CIL Subsidiary |
| CCL (Central Coalfields Ltd) | 12 | 2007–2024 | CIL Subsidiary |
| ECL (Eastern Coalfields Ltd) | 12 | 2007–2024 | CIL Subsidiary |
| MCL (Mahanadi Coalfields Ltd) | 12 | 2007–2024 | CIL Subsidiary |
| NCL (Northern Coalfields Ltd) | 12 | 2007–2024 | CIL Subsidiary |
| NEC (North Eastern Coalfields) | 12 | 2007–2024 | CIL Subsidiary |
| SECL (South Eastern Coalfields Ltd) | 12 | 2007–2024 | CIL Subsidiary |
| WCL (Western Coalfields Ltd) | 12 | 2007–2024 | CIL Subsidiary |
| CIL (Coal India Limited) | 12 | 2007–2024 | Company (aggregate) |
| SCCL (Singareni Collieries) | 6 | 2007–2011 | Company |
| NLC / NLCIL | 7 | 2007–2022 | Company (lignite) |
| All Mines India | 10 | 2013–2022 | National |

### Columns Available

| Column | Non-null | Description |
|--------|----------|-------------|
| year | 137 | Calendar or fiscal year |
| aggregation_level | 137 | National / Company / Subsidiary |
| entity_name | 137 | Organization name |
| fatal_accidents | 136 | Count of fatal accidents |
| fatalities | 135 | Count of deaths |
| serious_accidents | 136 | Count of serious accidents |
| serious_injuries | 136 | Count of serious injuries |
| coal_production_mt | 0 | ⚠️ Not available in safety chapters |
| fatality_rate_per_mt | 73 | Rate per million tonnes |
| fatality_rate_per_3lac_ms | 74 | Rate per 3 lakh man-shifts |
| serious_injury_rate_per_mt | 75 | Rate per million tonnes |
| serious_injury_rate_per_3lac_ms | 74 | Rate per 3 lakh man-shifts |
| mine_category | 137 | Mixed / Lignite/OC / All |
| workforce | 0 | ⚠️ Not in these tables |

### Additional Datasets

| File | Records | Description |
|------|---------|-------------|
| `star_rating_mine_level.csv` | 1,099 | Mine-level star ratings by subsidiary, 5 years |
| `sanket_causes_by_year.csv` | 180 | Reportable occurrences by cause, 2013–2022 |

---

## 3. Data Quality Assessment

### Strengths
1. **Genuine subsidiary-level accident data** for 8 CIL subsidiaries across 12+ years (2007–2024)
2. **Consistent schema** across years: fatal accidents, fatalities, serious accidents, serious injuries
3. **Fatality rates** (per MT and per 3 lakh man-shifts) available for ~53% of records
4. **Cause-of-accident breakdown** by year (18 cause categories × 10 years = 180 records)
5. **Mine-level star ratings** from 5 years with subsidiary breakdown
6. **All data verified from official government PDFs** — no synthetic or fabricated values

### Weaknesses
1. **No mine-level accident data** — finest granularity is subsidiary level (8 subsidiaries + CIL aggregate)
2. **Coal production (MT) column is entirely empty** — safety chapters don't contain production data; production data exists in Ch 9 but not extracted yet
3. **Workforce/man-shift data is entirely empty** — mentioned in rates but not separately tabulated
4. **Year 2012 is missing** — gap between 2011 and 2013 reports
5. **SCCL and NLC data is sparse** — only 6-7 records vs 12 for CIL subsidiaries
6. **Star Rating data is summary-level** — counts of mines by rating category, not individual mine scores
7. **No inspection, violation, or training count data** per subsidiary — mentioned in narratives, not tabulated

### Data Gaps

| Data Category | Available? | Notes |
|---------------|-----------|-------|
| Fatal accidents | ✅ 136/137 | Nearly complete |
| Fatalities | ✅ 135/137 | Nearly complete |
| Serious accidents | ✅ 136/137 | Nearly complete |
| Serious injuries | ✅ 136/137 | Nearly complete |
| Coal production | ❌ 0/137 | Available in MoC Ch9 (not yet extracted) |
| Workforce size | ❌ 0/137 | Only in separate manpower tables |
| Man-shifts | ❌ 0/137 | Implicit in rate denominators |
| Fatality rates | ⚠️ 73/137 | Available for 2007-2011 |
| Inspections count | ❌ | Not tabulated |
| Violations count | ❌ | Not tabulated |
| Training hours/persons | ❌ | CIL aggregate only, not per subsidiary |
| Mine-level data | ❌ | Not publicly available at mine level |
| Cause analysis | ✅ 180 | National level, by cause, 2013-2022 |
| Star ratings | ✅ 1,099 | Summary by subsidiary, 5 years |

---

## 4. ML Readiness Assessment

### Can this data support machine learning?

#### ❌ Mine-Level Classification — NOT POSSIBLE
- No mine-level accident, inspection, or violation data exists in any public Indian source
- Star ratings exist at mine level but contain only a single ordinal score, no input features
- This fundamentally differs from MSHA's mine-level records

#### ⚠️ Subsidiary-Level Classification — MARGINAL
- 8 CIL subsidiaries × ~12 years = ~96 observations
- **Too few observations** for reliable supervised learning (< 100 rows)
- Potential target: binary (high/low fatality subsidiary-year) or ordinal
- Features: lagged accident counts, fatality rates, subsidiary identity
- **Risk of overfitting** due to small N and entity-specific patterns
- Could work for **simple logistic regression or decision tree** with leave-one-year-out CV

#### ✅ Company-Level Time Series / Trend Analysis — FEASIBLE
- CIL + subsidiaries provide 12+ year time series for each entity
- Fatality rates show clear downward trends (amenable to trend modeling)
- Cause-of-accident data enables attribution analysis
- Star rating trends can be overlaid

#### ✅ National Trend Forecasting — FEASIBLE
- 10-year national time series from DGMS SANKET (2013-2022)
- Cause-wise breakdown enables decomposition
- Can combine with production data from Ch9 for rate modeling

### Recommended Modeling Approaches for Indian Data

| Approach | Feasibility | Min Requirements | Notes |
|----------|-------------|-----------------|-------|
| **Time series forecasting** (subsidiary-level fatalities) | ✅ Good | 12+ years per entity | ARIMA, exponential smoothing, or simple RNN |
| **Panel regression** (subsidiary × year) | ✅ Good | ~96 observations | Fixed-effects model with subsidiary dummies |
| **Classification** (high-risk subsidiary-year) | ⚠️ Marginal | ~96 obs, binary target | Logistic regression or small tree; risk of overfit |
| **Explainable AI** (SHAP on panel model) | ✅ Good | Panel regression output | SHAP values on features: lagged rates, subsidiary, trend |
| **Cause attribution** (national level) | ✅ Good | 180 cause-year records | Which causes drive fatality trends |
| **Deep learning** | ❌ Insufficient | Needs 1000s of records | Not viable with ~100 observations |

### Possible Target Variables

1. `fatalities` — count of deaths per subsidiary-year
2. `fatality_rate_per_mt` — rate per MT (normalised by production)
3. `serious_injuries` — count of serious injuries per subsidiary-year
4. Binary: `high_risk` = 1 if fatalities > median, else 0
5. Star rating category (from star rating data, if linkable)

---

## 5. Unresolved Limitations

1. **DGMS individual annual reports** — The DGMS website does not expose individual year PDFs for download; the SANKET consolidation covers 2013-2022 trends
2. **Coal Mine Star Rating Portal** — Mine-level individual scores require browser automation (dynamic JS/PHP); only summary PDFs are downloadable
3. **MoC Accident Portal** — Requires browser rendering; static fetch returned no data tables
4. **Production data** — Available in MoC Ch 9 (already downloaded as part of multi-chapter downloads) but not yet extracted into structured form
5. **2012 data gap** — MoC AR 2012-13 safety chapter was downloaded but table extraction yielded no parseable subsidiary tables (may be image-based)
6. **Private/proprietary data** — CIL subsidiary-level inspection counts, violation records, and training data are not published in annual reports

---

## 6. Recommendation

The Indian coal mine safety dataset is now substantially expanded from 42 → **137 structured records** plus **1,099 star rating records** and **180 cause-analysis records**.

However, the data is fundamentally different from MSHA:
- **No mine-level granularity** — only subsidiary/company level
- **~100 structured observations** — sufficient for panel regression and time series, but not deep learning
- **Missing production and workforce inputs** — can be partially filled from Ch 9

**For the thesis**, the most defensible approach is:
1. **Panel regression with explainable AI** (SHAP/LIME) on subsidiary × year data
2. **Time series forecasting** of fatality trends per subsidiary
3. **Cause attribution analysis** using SANKET cause data
4. Potentially augment with production data from MoC Ch 9 to compute and model fatality rates
