# Preprocessing and exploratory data analysis

## Scope

The model is a subsidiary-level count forecast using Indian coal safety data. The mine-wise Question 181 extraction is used only as a separate descriptive dataset. No foreign mining data, production estimates, workforce estimates, or imputed values enter this analysis.

## Source-panel assembly

1. Filter the historical company table to the eight CIL subsidiaries and exclude CIL aggregate observations.
2. Add the 1999 subsidiary source rows from the DGMS source-observation record to provide a lag for the 2000 target.
3. Use the row-level primary-source values from the previous fatal-accident verification ledger for 2017–2023, not a candidate value where it differs from the inspected source.
4. Retain source report, table, page, URL, verification status and source-vintage notes with every row.
5. Join each target to only the same subsidiary's immediately preceding calendar-year count. No missing year is filled or bridged.
6. Keep 2024–2025 outside the training and scored-test panels.

## Structural results

| Dataset | Rows × columns | Period / grain | Result |
|---|---:|---|---|
| Selected source panel | 200 × 15 | 1999–2023; 8 subsidiary-year rows/year | Balanced keys, 0 duplicate keys, no missing fatal-accident target, CIL excluded. |
| Supervised modeling rows | 192 × 16 | Target years 2000–2023 | 136 training rows (2000–2016); 56 test rows (2017–2023); one-year lags align exactly. |
| Mine-level Q181 extraction | 502 × 13 | Accident-listed mine/state/year, 2020–2024 | Five outcome fields remain separate; no exact duplicate keys; names are not stable IDs. Not model input. |
| Existing expanded Indian safety file | 155 × 19 | Mixed level, 2007–2024 | Kept separate; production/workforce blank in all rows and several outcome fields have missing values. Not model input. |

## Descriptive summary of selected fatal-accident counts

The 200 selected source rows have mean 6.45, median 6, minimum 0, maximum 26 fatal accidents per subsidiary-year. This is a descriptive summary of source-selected counts; it is not an exposure-adjusted risk rate. The subsidiary sums below are arithmetic summaries, not separately published CIL aggregates.

| Subsidiary | Rows | Sum across 1999–2023 | Mean | Median | Min–max |
|---|---:|---:|---:|---:|---:|
| BCCL | 25 | 228 | 9.12 | 9 | 2–26 |
| CCL | 25 | 138 | 5.52 | 5 | 1–12 |
| ECL | 25 | 238 | 9.52 | 8 | 1–21 |
| MCL | 25 | 94 | 3.76 | 4 | 0–10 |
| NCL | 25 | 97 | 3.88 | 3 | 1–12 |
| NEC | 25 | 11 | 0.44 | 0 | 0–2 |
| SECL | 25 | 272 | 10.88 | 11 | 3–20 |
| WCL | 25 | 212 | 8.48 | 9 | 1–15 |

![Selected CIL subsidiary source-vintage counts](/Users/bhavyadavid/Desktop/coal-mine-safety-risk-forecasting/indian_coal_safety_data/capstone_submission_20261026/subsidiary_fatal_accident_trends.png)

The plot shows source-selected subsidiary series. It must be read with the source-vintage exception register, particularly for 2005, 2010–2011, 2014–2015, 2021 and 2022.

## Missingness and overlap findings

- The modeling feature and target fields are complete for all 192 rows. No imputation is performed.
- Dataset A and B substantially overlap in underlying company-year observations; they are not concatenated.
- Dataset D overlaps A/B by entity and year and contains national/company/subsidiary levels; it is not added to the model.
- Mine-level rows are not company-year records and are not converted into a company-level feature or target.
- The source files have reporting and definition caveats; full source-vintage reconciliation remains incomplete.

## Reproduction

Run `venv/bin/python ml/india_pipeline.py` from the project root. It writes only the new versioned outputs under this folder. It never reads `data/raw/` and does not call the legacy MSHA pipeline.
