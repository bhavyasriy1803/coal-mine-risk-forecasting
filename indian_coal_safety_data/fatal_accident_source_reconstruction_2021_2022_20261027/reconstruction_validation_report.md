# Reconstruction validation report: 2021–2022 fatal accidents

## Scope and structural checks

- Expected scope: 8 subsidiaries × 2 reporting years × 5 source editions per year = **80 source observations**.
- Actual output: **80 rows** (40 for 2021, 40 for 2022).
- Unique key `(reporting_year, subsidiary, source_id, measure)`: **80/80 unique**; duplicate keys: **0**.
- Entity coverage: all eight subsidiaries appear in both reporting years.
- Measure coverage: `fatal_accidents` only; fatalities, serious accidents and serious injuries are not mixed into the output.
- Each source edition-year combination contains exactly eight subsidiary rows:
- 2021, `DGMS_SANKET_2024`: 8 subsidiary rows.
- 2021, `MOC_AR_2021_22`: 8 subsidiary rows.
- 2021, `MOC_AR_2022_23`: 8 subsidiary rows.
- 2021, `MOC_AR_2023_24`: 8 subsidiary rows.
- 2021, `MOC_AR_2024_25`: 8 subsidiary rows.
- 2022, `DGMS_SANKET_2024`: 8 subsidiary rows.
- 2022, `MOC_AR_2022_23`: 8 subsidiary rows.
- 2022, `MOC_AR_2023_24`: 8 subsidiary rows.
- 2022, `MOC_AR_2024_25`: 8 subsidiary rows.
- 2022, `MOC_AR_2025_26`: 8 subsidiary rows.
- All rows carry source organization, report title/edition, source ID, table/statement, printed page, PDF page, official URL, local source path and rendered-check reference where supplied by the existing comparison ledger. The reviewed table pages do not provide a publication date beyond the report edition; no date was invented.

## Values, periods and statuses

- Period classifications: `complete_calendar_year_subject_to_reconciliation`: 54, `entity_not_listed`: 2, `partial_calendar_year_through_november`: 24.
- Value representations: `entity_not_listed_in_source`: 2, `explicit_numeric_zero`: 13, `numeric_value`: 65.
- Explicit numeric zeroes are retained as numeric `0`; DGMS unlisted NEC records have blank numeric values and `entity_not_listed_in_source` representation. Missing/unlisted is never converted to zero.
- Inherited 2021 candidate values: **8/8** excluded as complete-year outcomes because they are through-November or repeat the partial series with a period ambiguity.
- Inherited 2022 candidate values: **8/8** excluded because the lineage trace confirms year-column-to-measure-column misassignment. Raw fatal-accident field values are preserved only as candidate metadata.
- No CIL aggregate rows are present.

## Full-year agreement and conflict counts

- Entity-year comparisons (not publication-row counts): **9 agreements**, **5 unresolved numeric conflicts**, and **2 DGMS NEC omissions**.
- By year: 2021 has 3 agreements, 4 conflicts, 1 unlisted; 2022 has 6 agreements, 1 conflict, 1 unlisted.
- Publication-row status counts include repeated editions and therefore are not independent observations: `DGMS_entity_unlisted_no_cross_source_agreement`: 7, `cross_source_numeric_agreement_status_qualifications_retained`: 33, `not_comparable_to_full_year`: 24, `unresolved_cross_source_conflict`: 16.
- Conflicts remain unresolved; no source precedence was imposed. Ministry reconciliation qualifications and DGMS status-not-stated notes remain attached.

## Feasibility implication

The reconstruction adds 9 source-agreement entity-year candidates (2021: NCL, SECL, WCL; 2022: BCCL, ECL, MCL, NCL, SECL, WCL) that may be represented in a separately versioned target table after policy review. It does not repair the inherited 2021 or 2022 candidate rows. This modestly improves potential later-year source coverage, but does not by itself make chronological evaluation defensible: 2017 still has no eligible inherited target, the 2021–2022 values retain source-status qualifications or conflicts, and predictors and adequate contiguous test coverage have not been established.

## Preservation

Only the three files in this new reconstruction folder were created. The source-selection policy, existing ledgers and candidate datasets, previous reports, source PDFs, code and dashboard were not modified. No model or pipeline was run.
