# Indian coal-safety data documentation

## What is included

This capstone bundle contains two separate analytical levels:

1. **Company/subsidiary forecasting panel:** 200 source-selected rows covering 1999–2023, eight CIL subsidiaries, one observation per subsidiary and calendar year. It contains `fatal_accidents` and row-level source provenance. CIL aggregate rows are excluded.
2. **Mine-level descriptive records:** the original 502-row Lok Sabha Question 181 extraction for 2020–2024. The five measures remain distinct. These records are displayed separately and are not used to fit the company model.

The CSV `company_year_selected_source.csv` is a derived, reproducible model input. It does not replace or change any earlier dataset. `company_year_model_samples.csv` pairs each target year with exactly the preceding calendar year's count and provenance. The 1999 record provides the lag for the first 2000 target; there are 136 training observations for 2000–2016 and 56 chronological test observations for 2017–2023.

## Field definitions

### `company_year_selected_source.csv`

| Field | Meaning |
|---|---|
| `reporting_year` | Calendar year of the reported outcome. |
| `subsidiary` | One of BCCL, CCL, ECL, MCL, NCL, NEC, SECL, WCL. |
| `fatal_accidents` | Fatal accident events reported by the selected source. Not fatalities/persons killed. |
| `source_observation_id` | Stable project-local identifier for this source row. |
| `source_organization`, `source_document` | Publishing agency and exact report title where established. |
| `source_table`, `printed_page`, `pdf_page`, `source_url` | Table and locator provenance. Page values may be unavailable or inherited in older rows; inspect the cited report before quoting. |
| `reporting_status` | Source status, reporting-period caveat, or provisional note as available. |
| `source_verification` | Verification class inherited from the named prior audit. A match to one table does not make the figure uniquely authoritative across all official sources. |
| `inherited_candidate_value` | Earlier candidate count for 2017–2023 where available. A difference is preserved rather than silently repaired. |
| `source_selection` | Explicit rule used to select the reproducible row vintage. |
| `source_issue_note` | Known conflict, revision, partial-period issue, or limitation for the row. |

### `company_year_model_samples.csv`

| Field | Meaning |
|---|---|
| `target_year` | Year whose fatal-accident count is predicted. |
| `subsidiary` | Prediction unit. |
| `lag1_fatal_accidents` | Previous calendar year's reported count for the same subsidiary; no gap is bridged. |
| `fatal_accidents_next_year` | Target count in `target_year`. |
| `feature_source_*` | Provenance of the lagged input. |
| `target_source_*` | Provenance/status of the outcome label. |
| `split` | Chronological candidate split, `train_candidate` through 2016 or `test_candidate` for 2017–2023. |

## Source selection and vintages

- 1999 values come from the project’s source-observation record for DGMS Annual Report 2006 Tables 2.8–2.9.
- 2000–2016 values are the eight subsidiary rows in the previously audited `historical_company_safety_2000_2016.csv`. That audit reports all 612 measure cells agree with their cited source tables; several source-vintage and reconciliation conflicts remain.
- 2017–2023 values come from the directly inspected source value in `project_audit_20261026_fatal_accident_verification/fatal_accident_source_verification_ledger_1999_2025.csv`. The full-year MCL 2017 table value is used instead of its inherited November-only candidate. The later inspected MoC 2021 vintage and the MoC 2022 table values are used; competing values remain in `source_vintage_exceptions.csv`.
- This policy creates one repeatable panel for a limited forecasting exercise. It is **not** a determination that the selected value is the final, corrected or uniquely true value when official publications disagree.
- 2024 and 2025 are excluded from training and the scored test. 2024 has a full-year MoC source but a CIL aggregate/subsidiary sum mismatch; 2025 is through November in the available source vintage.

## Other existing Indian data

The source register records the historical company panel, expanded 1999–2025 panel and source observations, Q181 mine-level data, expanded mixed-level 155-row data, national summary, production file and star-rating records. All 711 pre-existing CSVs outside this new capstone folder under `indian_coal_safety_data/` were structurally catalogued in `indian_csv_inventory.csv`; the file lists dimensions, missing cells and exact duplicate rows. Extracted table CSVs are source artifacts, not independent observations or automatically model-ready records.

The 155-row expanded file mixes company, subsidiary and national observations, and its workforce/production columns are blank. It is not a training set. The production table uses fiscal years; no automatic calendar-year join was made. Star-rating rows are selected lists, contain exact duplicate full rows, and are not a complete operating-mine roster.

## Missingness and duplicate checks

- Selected company panel: 200 rows, 15 columns, one row for each of 25 years × 8 subsidiaries, no duplicate `(reporting_year, subsidiary)` keys, no missing target or source identifiers, and no CIL aggregate row.
- Supervised panel: 192 rows, 16 columns, each target year 2000–2023 has eight subsidiaries and a real prior-year input; no CIL aggregate rows.
- Mine Q181 CSV: 502 rows, all five measure columns and keys populated, no duplicate exact `(state, year, mine_name)` key. Ten mine-name records were previously flagged for review. Exact-key uniqueness does not establish stable mine identity; two Kalyan Khani records are a known same-year identity/duplicate candidate.
- Missing mine rows are not zeros. The parliamentary annexure does not establish the full set of operating mines or zero-event semantics.

## Data provenance

See `indian_data_source_register.csv`, `company_year_selected_source.csv`, `source_vintage_exceptions.csv`, and the source-verification files linked in the register. The original data, backups, PDFs and historic audit folders remain separate and are not rewritten by this capstone bundle.
