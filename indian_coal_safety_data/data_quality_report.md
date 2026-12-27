# Indian Coal Mine Safety Data — Quality Report

## 1. Executive Summary

This report documents the collection, extraction, and validation of Indian coal mine safety data from official government sources. The data was collected for the MCA capstone project: *"Explainable AI-Based Coal Mine Safety Risk Assessment and Trend Analysis Using Indian Mining Data."*

**Key Finding:** India does **not** publish mine-level safety data publicly. The best available data is at the **national aggregate** and **company aggregate** level. This fundamentally limits ML risk classification to company-level or national trend analysis, not mine-level forecasting.

---

## 2. Sources Successfully Accessed

| # | Source | Status | Data Obtained |
|---|--------|--------|---------------|
| 1 | **DGMS SANKET 2024** (PDF, 316 pages) | ✅ Downloaded, 12 tables extracted | National all-mines fatal/serious accidents 2013–2022 |
| 2 | **MoC Annual Report 2024-25 Ch8** (Safety) | ✅ Downloaded, 14 tables extracted | CIL manpower by subsidiary, CIL safety stats 2023–2024 |
| 3 | **MoC Annual Report 2024-25 Ch9** (Production) | ✅ Downloaded | Production statistics |
| 4 | **MoC Annual Report 2023-24 Ch8** | ✅ Downloaded | Safety stats 2022–2023 |
| 5 | **MoC Annual Report 2022-23 Ch8** | ✅ Downloaded | Safety stats 2021–2022 |
| 6 | DGMS Annual Reports page | ⚠️ Investigated, no bulk download | SANKET consolidates key trends |
| 7 | Coal Mine Star Rating Portal | ⚠️ Dynamic page, not extractable | Requires browser; ratings ≠ accident data |
| 8 | Coal Controller Organisation | ⚠️ Investigated | Mine listings only, no safety data |
| 9 | MoC Coal Statistics page | ⚠️ Investigated | Production only, no safety data |

---

## 3. Data Coverage

### 3.1 Years Successfully Covered

| Aggregation Level | Years | Record Count | Source |
|---|---|---|---|
| **National (All Mines)** | 2013–2022 | 10 records | DGMS SANKET 2024 (verified from PDF) |
| **Company (CIL)** | 2023–2024 | 2 records | MoC Annual Report 2024-25 Ch8 |
| **Company (Subsidiaries — manpower only)** | 2023–2025 | 30 records | MoC Annual Report 2024-25 Ch8 Page 4 |
| **Total** | 2013–2025 | **42 records** | — |

### 3.2 Years for Which Data Could Not Be Found

- **2000–2012:** DGMS SANKET 2024 starts from 2013. Earlier data exists in individual DGMS annual reports (not bulk-downloadable).
- **2025–2026:** No final annual data published yet. Only partial 2024 data available (up to November 2024).

---

## 4. Extracted Records Summary

### 4.1 National All-Mines Data (from SANKET PDF Page 19–20)

| Year | Fatal Accidents | Fatalities | Serious Accidents | Seriously Injured |
|------|----------------|------------|-------------------|-------------------|
| 2013 | 77 | 82 | 456 | 468 |
| 2014 | 59 | 62 | 379 | 394 |
| 2015 | 54 | 55 | 302 | 316 |
| 2016 | 67 | 94 | 269 | 279 |
| 2017 | 56 | 61 | 266 | 272 |
| 2018 | 49 | 62 | 265 | 279 |
| 2019 | 51 | 56 | 193 | 204 |
| 2020 | 48 | 53 | 117 | 138 |
| 2021 | 43 | 51 | 186 | 193 |
| 2022 | 24 | 28 | 181 | 190 |

> **⚠️ CRITICAL NOTE:** These figures are for **ALL mines** (coal + non-coal combined). The SANKET report does not provide a separate coal-only national summary in these tables.

### 4.2 CIL Coal-Specific Safety Data (from MoC AR 2024-25)

| Year | Fatal Accidents | Fatalities | Serious Accidents | Serious Injuries | Status |
|------|----------------|------------|-------------------|------------------|--------|
| 2023 | 26 | 29 | 34 | 45 | Full year |
| 2024 | 22 | 24 | 28 | 34 | Up to Nov 2024 |

### 4.3 CIL Subsidiary Manpower (from MoC AR 2024-25 Ch8 Page 4)

| Company | 01.04.2023 | 01.04.2024 | 01.01.2025 |
|---------|-----------|-----------|-----------|
| ECL | 51,074 | 48,711 | 47,678 |
| BCCL | 37,037 | 33,920 | 32,599 |
| CCL | 34,975 | 33,990 | 33,420 |
| WCL | 34,390 | 33,352 | 32,442 |
| SECL | 41,832 | 39,528 | 37,959 |
| MCL | 21,827 | 21,493 | 21,184 |
| NCL | 13,753 | 13,770 | 13,466 |
| NEC | 667 | 585 | 558 |
| **CIL Total** | **239,210** | **228,861** | **222,692** |

---

## 5. Missing Fields and Data Gaps

| Field | Availability |
|-------|-------------|
| Mine name | ❌ Not available (no mine-level data published) |
| Mine-level accidents | ❌ Not available |
| Mine-level violations | ❌ Not available |
| Mine-level inspections | ❌ Not available |
| Mine-level employee hours | ❌ Not available |
| Company-level accidents | ✅ CIL aggregate only (2023–2024) |
| Company-level production | ✅ Available from MoC reports |
| Subsidiary-level manpower | ✅ Available (ECL, BCCL, CCL, etc.) |
| Subsidiary-level accidents | ❌ Not published separately |
| National-level fatal/serious accidents | ✅ 2013–2022 (all mines combined) |
| Accident causes | ✅ Partial (SANKET pages 22–26, categories like roof fall, machinery, transport) |
| Mine category (UG/OC) | ✅ Partial (SANKET has UG vs OC breakdown for some tables) |

---

## 6. Duplicate Records and Handling

- **No duplicates detected.** National-level and company-level records are kept in separate rows with distinct `aggregation_level` tags.
- Manpower data has three time points (2023, 2024, 2025) per company — these are not duplicates; they are different reporting dates.

---

## 7. Differences in Reporting Definitions

| Issue | Detail |
|-------|--------|
| **SANKET scope** | Covers ALL mines (coal + metalliferous + oil). Coal-only subset is not separately tabulated in the extracted tables. |
| **MoC scope** | Covers coal mines only, specifically CIL and SCCL. |
| **Reporting period** | DGMS uses calendar year (Jan–Dec). MoC reports use financial year (Apr–Mar) but safety stats within them use calendar year. |
| **Fatality rate** | DGMS uses "fatalities per million tonnes of coal raised." MoC uses the same metric. Neither uses "per 200,000 employee hours" (the MSHA standard used in the US dataset). |

---

## 8. Provisional/Partial-Year Data

- **2024 data:** Available only up to November 2024 (partial year), sourced from MoC AR 2024-25 Chapter 8.
- Clearly marked as `partial_year_up_to_nov` in the CSV `data_status` column.

---

## 9. ML Readiness Assessment

### Can this data support mine-level ML risk classification?

**❌ No.** The fundamental requirement for ML risk classification (as in the existing MineSight system) is:
- Per-mine, per-year records with accidents, violations, inspections, production, and employee hours.
- India does not publish this granularity publicly.

### What can this data support?

| Analysis Type | Feasible? | Detail |
|---|---|---|
| **National trend analysis** | ✅ Yes | 10 years of annual fatal/serious accident trends |
| **Descriptive safety assessment** | ✅ Yes | Compare fatalities across years, compute rates |
| **Company-level comparison** | ⚠️ Limited | Manpower by CIL subsidiary exists; accidents only at CIL aggregate |
| **Mine-level risk forecasting** | ❌ No | No mine-level data publicly available |
| **Cause-wise analysis** | ⚠️ Limited | SANKET has cause breakdowns (pages 22–26) for all mines |

### Recommendation for the Capstone

The existing MineSight pipeline (trained on MSHA data) **cannot be directly retrained** on Indian data due to the absence of mine-level records. However, the Indian data can be used for:

1. **Trend Analysis Module:** Add a dashboard section showing Indian coal mine safety trends alongside US trends.
2. **Comparative Analysis:** Compare Indian national rates with US national rates.
3. **Descriptive Risk Assessment:** Present Indian industry-wide safety metrics and classify years/companies as improving or declining.
4. **Future Work Section:** Document that if DGMS releases mine-level data, the pipeline is data-agnostic and can be adapted.

---

## 10. Extraction and Verification Limitations

1. **SANKET PDF is image-heavy:** Many charts are embedded images, not extractable by text tools. The 12 tables extracted are the text-based ones.
2. **Coal-only national data gap:** SANKET combines coal and non-coal mines. Coal-specific national accident data would require cross-referencing multiple DGMS annual reports.
3. **Earlier years (2000–2012):** Data exists in individual DGMS annual reports but these were not available for automated bulk download.
4. **Star Rating Portal:** Dynamic web application requiring interactive browser automation; could not be scraped in this session.
5. **Subsidiary-level accident data:** MoC reports aggregate CIL accidents; individual subsidiary accident counts are not published in the downloaded chapters.

---

## 11. Files Produced

| File | Records | Description |
|------|---------|-------------|
| `source_inventory.csv` | 9 entries | All investigated sources with status |
| `indian_coal_safety_data.csv` | 42 records | Verified extracted data |
| `data_quality_report.md` | — | This report |
| `DGMS_SANKET_2024.pdf` | 316 pages | Downloaded source PDF |
| `MoC_AR_2024-25_Chapter8.pdf` | — | Safety chapter |
| `MoC_AR_2024-25_Chapter9.pdf` | — | Production chapter |
| `MoC_AR_2023-24_*.pdf` | — | Prior year safety/production |
| `MoC_AR_2022-23_*.pdf` | — | Prior year safety/production |
| `sanket_table_p*.csv` | 12 files | Raw tables extracted from SANKET |
| `moc_ch8_*.csv` | 14 files | Raw tables extracted from MoC Ch8 |
| `extract_and_compile.py` | — | Extraction script |

---

*Report generated: 2026-10-24*
*Data extracted from official Indian government sources only*
*No values fabricated, interpolated, or generated synthetically*
