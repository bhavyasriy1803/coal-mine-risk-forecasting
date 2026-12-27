# Addendum: lineage trace for inherited 2022 CIL subsidiary values

**Audit date:** 2026-10-27  
**Scope:** trace the 2022 values in the inherited panel through upstream source files and the Ministry table. This addendum does not modify or replace any dataset.

## Finding

The inherited 2022 row has a confirmed **year-column-to-measure-column misassignment**. For each of the eight subsidiaries, its four values under `fatal_accidents`, `fatalities`, `serious_accidents`, and `serious_injuries` exactly equal its **fatal-accident counts for 2019, 2020, 2021, and 2022**, respectively, in Ministry of Coal Annual Report 2022–23 Table 4. The same mapping holds for the separate CIL aggregate row in the source-observation ledger.

Example: the BCCL candidate row for 2022 contains **6, 2, 2, 3**. The table’s BCCL fatal-accident columns show **2019=6, 2020=2, 2021=2, 2022=3**. Those year values were assigned to the four different measure fields under reporting year 2022. The trace CSV establishes this exact pattern for all eight subsidiaries and CIL aggregate.

## Lineage findings

- The 2022 values are identical in the historical panel’s original and v2 files and in the expanded candidate panel. No later candidate-building step changed them.
- The source-observation ledger gives the rows IDs `PROJECT_EXTRACT_2022_*`, cites MoC Annual Report 2022–23 and locates them at `p17_t0`. Its verification note says the primary table had not been checked for those rows and page-level rechecking was still required. It contains no cell-level mapping or extraction script.
- The project builder `indian_coal_safety_data/historical_expansion_20261026/build_candidates.py` copies the reconciled panel and source ledger; it does not calculate or remap the 2022 values. The misassignment therefore predates that builder.
- The saved extracted table CSV is `indian_coal_safety_data/expanded_collection/extracted_tables/moc_MoC_AR_2022-23_safety_ch8_1_p17_t0.csv`. Its flattened cells contain multiple year columns. The rendered original PDF table on printed p.195/PDF p.17 confirms the years and row alignment. The extracted table is consistent with the source; the inherited panel's measure labels are not.
- No upstream transformation script that introduced the bad field mapping was found. The exact numerical pattern confirms the misassignment, but the responsible earlier code line or manual operation cannot be identified from surviving project artifacts.

## Published values and aggregate check

Table 4’s 2019–2022 fatal-accident aggregates are **30, 29, 23, 17**. The inherited 2022 CIL aggregate fields repeat this sequence. The inherited 2022 subsidiary sums are **30, 29, 23, 17**. The table’s actual 2022 subsidiary measures sum to and are published as CIL totals **17 fatal accidents, 19 fatalities, 60 serious accidents, and 66 serious injuries**. The 2022 column is explicitly “upto Nov.”, so these are partial-year values and must not be presented as full-year outcomes.

Of the 32 subsidiary candidate cells, **26 conflict** with the actual 2022 measure cells and **6 happen to match** (BCCL serious accidents, CCL fatal accidents, and NEC’s four explicit zeros). The separate CIL aggregate candidate conflicts with all four actual 2022 aggregate measures. The apparent six matches do not validate the corrupted row.

## Trace ledger and validation

`candidate_2022_lineage_trace.csv` has **36 rows**: 8 subsidiaries × 4 fields plus 4 separate CIL aggregate trace rows. All 36 candidate cells exactly match the corresponding 2019–2022 fatal-accident value in the source table. Keys are unique; upstream v1 and v2 values match the candidate values; numeric zeroes in NEC remain source-reported zeroes. The CSV records the true 2022 measure value separately from the mapped fatal-accident source cell.

Input SHA-256 checksums at audit time:

| Input | SHA-256 |
|---|---|
| `candidate_panel` (`indian_coal_safety_data/historical_expansion_20261026/B_cil_subsidiary_candidate_1999_2025.csv`) | `d5ee4e0072360783dac98f3e74286a83580aa13bdd7ca2b19e46e0fc6da869a3` |
| `source_observation_ledger` (`indian_coal_safety_data/historical_expansion_20261026/B_subsidiary_source_observations_1999_2025.csv`) | `8e9aee7e1fb9244db8653932f426fb1a0ea086a043b8a71ee9cfe337def923db` |
| `upstream_panel_v1` (`indian_coal_safety_data/historical_company_safety/expansion_1999_2025/historical_company_safety_reconciled_1999_2025.csv`) | `d0230511bb50f24d93f4cedc90a45d402936b049ab383227943612a388c16c1e` |
| `upstream_panel_v2` (`indian_coal_safety_data/historical_company_safety/expansion_1999_2025/historical_company_safety_reconciled_1999_2025_v2.csv`) | `d0230511bb50f24d93f4cedc90a45d402936b049ab383227943612a388c16c1e` |
| `upstream_source_ledger_v2` (`indian_coal_safety_data/historical_company_safety/expansion_1999_2025/historical_company_safety_source_observations_v2.csv`) | `8e9aee7e1fb9244db8653932f426fb1a0ea086a043b8a71ee9cfe337def923db` |
| `extracted_table_csv` (`indian_coal_safety_data/expanded_collection/extracted_tables/moc_MoC_AR_2022-23_safety_ch8_1_p17_t0.csv`) | `943fb0ed159d33be96d08bcdd283f2bff8634bd06ecb339a1760f2f5637d724e` |
| `official_pdf_copy` (`indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/sources/MoC_AR_2022-23_safety_ch8_1.pdf`) | `6b371aaf00582168c174073c0d5d99fda07370926a9cd569e7c44e472bc650b5` |


## Handling

The inherited 2022 fields are confirmed invalid as 2022 outcomes. No candidate dataset, source ledger, previous report, code, model, or pipeline was changed. No corrected modeling panel was created. Any future derived dataset should use separately documented 2022 source values and retain their up-to-November coverage, while preserving the original corrupted rows in their original files.

## Output

- `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/candidate_2022_lineage_trace.csv`
- `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/candidate_2022_lineage_trace_report.md`
