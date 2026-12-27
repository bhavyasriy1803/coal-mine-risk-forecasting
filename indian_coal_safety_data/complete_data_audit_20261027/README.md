# MineSight data audit workspace

This dated audit is a navigation and quality layer over the existing project files. It does not replace or copy the original datasets.

## Start here

1. `final_audit_report.md` — findings, limits, recommendations, and project data lineage.
2. `complete_dataset_inventory.csv` — file-level index of Indian archive files, related literature, excluded legacy data paths, and inspected code references.
3. `source_document_table_index.csv` — PDF screening, source-table/page locators, extraction status, and known source citations.
4. `dataset_quality_and_verification_register.csv` — source families and their actual analytical limits.
5. `predictor_readiness_register.csv` — availability, time basis, and modeling suitability by risk factor.
6. `recent_records_2021_2025.csv` — manifest to separate grain-specific recent record tables.
7. `duplicate_and_overlap_register.csv` — byte-identical copies and documented lineage/overlap relationships.
8. `exclusion_and_unresolved_records.csv` — open source conflicts, exclusions, and data gaps.

## Important interpretation rules

- Keep national, state, CIL aggregate, subsidiary, mine-year, and selected-event records separate.
- Repeated editions are provenance, not additional independent observations.
- A listed mine row with an explicit zero is different from a mine absent from the report. Never infer zero from absence.
- Keep calendar-year outcomes separate from financial-year production/exposure.
- Treat source statuses as row- and source-specific; a file-level status does not verify every cell.
- The 2021–2025 company-level observations remain in separate source-vintage files; no new eligible target rows were added by this audit.
- No source data were newly extracted. The `newly_extracted_data/` directory explains why it is empty and links to prior verified tables.
- MSHA/foreign legacy inputs and outputs are cataloged by path only and excluded from final MineSight data, training, evaluation, and reporting.

`project_file_catalog.csv` was left unchanged. It is short by 10 entries relative to the pre-audit file census; use the addendum in this folder for those paths and this audit's outputs.
