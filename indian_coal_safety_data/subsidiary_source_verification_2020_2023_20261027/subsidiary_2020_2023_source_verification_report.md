# CIL subsidiary source verification: 2020–2023

**Audit date:** 2026-10-27  
**Scope:** eight CIL subsidiaries × 2020–2023 × four distinct measures, compared against relevant Ministry of Coal and DGMS source editions.

## Executive summary

The source comparison ledger contains **512 source-edition cells**: **303 match** the inherited candidate, **197 conflict**, and **12 are not listed** (NEC in DGMS SANKET; omission is not zero). The comparison cells represent repeated publication values, not independent accident observations.

2020 candidate values match the Ministry tables. The 2021 candidate values match earlier values explicitly labelled through November, but later Ministry full-year tables and DGMS SANKET publish different figures. Inherited 2022 values conflict with 26 of the 32 cells in the cited Ministry 2022–23 Table 4; six cells happen to match, including all four explicit NEC zeros. The candidate's 2022 subsidiary sums still differ from all four CIL aggregates. The 2023 candidate matches the Ministry 2023–24 company table. DGMS SANKET disagrees with Ministry data for 2020–2022. No conflicting source value was silently selected or changed.

## Existing inputs and method

Read-only inputs inspected: `indian_coal_safety_data/historical_expansion_20261026/B_cil_subsidiary_candidate_1999_2025.csv` (216 rows, 12 columns) and `B_subsidiary_source_observations_1999_2025.csv` (252 rows, 25 columns), plus prior verification reports. The candidate panel contains 32 scoped subsidiary-year rows. The builder was inspected but not executed. Candidate values and their source IDs are retained exactly as inherited.

The source pages were rendered and visually inspected. Table titles, year headings, subsidiary rows, CIL totals and relevant notes were checked. Rendered images are in `rendered/`; copies of source PDFs are in `sources/`. The copies are byte-identical to existing local PDF copies; no download or pipeline/model run occurred.

## Source editions inspected

| Edition | Table and locator | Reporting coverage/status |
|---|---|---|
| Ministry of Coal Annual Report 2021–22, *Safety in Coal Mines* | Table 4; printed p.177, PDF p.7 | 2020 full calendar year; 2021 through November. Calendar-year statistics, subject to DGMS reconciliation. |
| Ministry of Coal Annual Report 2022–23, Chapter 14 | Table 4; printed p.195, PDF p.17; Table 2 aggregate cross-check printed p.194/PDF p.16 | 2020; 2021 values repeat the prior partial values but Table 4 does not mark 2021 partial; 2022 through November. Table 2 separately reports 2021 aggregate values that conflict with Table 4. |
| Ministry of Coal Annual Report 2023–24, Chapter 14 | Table 4; printed p.196, PDF p.18; 2023 cross-check Table 3, printed p.195/PDF p.17 | 2021–23 calendar year; 2024 through March. Statistics subject to DGMS reconciliation. |
| Ministry of Coal Annual Report 2024–25, Chapter 14 | Table 4; printed p.187, PDF p.19 | 2021–23 repeated calendar-year columns; 2024 through November. Subject to DGMS reconciliation. |
| Ministry of Coal Annual Report 2025–26, Chapter 14 | Table 4; printed pp.187–188, PDF pp.21–22 | 2022–23 repeated calendar-year columns; 2025 through November. Subject to DGMS reconciliation. |
| DGMS, *SANKET: Statistical Analysis & Numbers: Key Evaluation of Trends in Coal Mine Accidents 2016–2022* | Statements 7.2, 8.2, 9.2; printed pp.189, 226, 263; PDF pp.203, 240, 277 | 2020–22 calendar-year statement tables; no provisional/final status on these pages; NEC not listed. |

Exact official URLs, source copy paths, checksums, byte sizes and visual-image paths are in `source_manifest.csv`. The Ministry Annual Report 2020–21 safety chapter was sampled for context (printed pp.137–142); those sampled pages contain narrative safety material and were not used as numeric evidence. Report publication dates are not printed on the inspected table pages; editions are identified by the report title/year.

## Comparison counts

### By publication edition

| Source edition | Cells | Match | Conflict | Not listed |
|---|---:|---:|---:|---:|
| MOC_AR_2021_22 | 64 | 64 | 0 | 0 |
| MOC_AR_2022_23 | 96 | 70 | 26 | 0 |
| MOC_AR_2023_24 | 96 | 61 | 35 | 0 |
| MOC_AR_2024_25 | 96 | 61 | 35 | 0 |
| MOC_AR_2025_26 | 64 | 39 | 25 | 0 |
| DGMS_SANKET_2024 | 96 | 8 | 76 | 12 |

### By year

| Year | Cells | Match | Conflict | Not listed |
|---:|---:|---:|---:|---:|
| 2020 | 96 | 66 | 26 | 4 |
| 2021 | 160 | 114 | 42 | 4 |
| 2022 | 160 | 27 | 129 | 4 |
| 2023 | 96 | 96 | 0 | 0 |

### By measure

| Measure | Cells | Match | Conflict | Not listed |
|---|---:|---:|---:|---:|
| fatal_accidents | 128 | 76 | 49 | 3 |
| fatalities | 128 | 72 | 53 | 3 |
| serious_accidents | 128 | 78 | 47 | 3 |
| serious_injuries | 128 | 77 | 48 | 3 |

### Conflict grouping

| Source edition | Year | Conflicting cells | Subsidiaries affected |
|---|---:|---:|---|
| MOC_AR_2022_23 | 2022 | 26 / 32 | BCCL, CCL, ECL, MCL, NCL, SECL, WCL |
| MOC_AR_2023_24 | 2021 | 10 / 32 | CCL, ECL, SECL, WCL |
| MOC_AR_2023_24 | 2022 | 25 / 32 | BCCL, CCL, ECL, MCL, NCL, SECL, WCL |
| MOC_AR_2024_25 | 2021 | 10 / 32 | CCL, ECL, SECL, WCL |
| MOC_AR_2024_25 | 2022 | 25 / 32 | BCCL, CCL, ECL, MCL, NCL, SECL, WCL |
| MOC_AR_2025_26 | 2022 | 25 / 32 | BCCL, CCL, ECL, MCL, NCL, SECL, WCL |
| DGMS_SANKET_2024 | 2020 | 26 / 32 | BCCL, CCL, ECL, MCL, NCL, SECL, WCL |
| DGMS_SANKET_2024 | 2021 | 22 / 32 | BCCL, CCL, ECL, MCL, NCL, SECL, WCL |
| DGMS_SANKET_2024 | 2022 | 28 / 32 | BCCL, CCL, ECL, MCL, NCL, SECL, WCL |

## Findings and unresolved discrepancies

### 2020

MoC 2021–22 Table 4 reports 29/30/73/80 for the CIL aggregate (fatal accidents/fatalities/serious accidents/serious injuries); the 8 subsidiaries sum to those values and match the inherited candidate in 32/32 cells. MoC 2022–23 repeats these values. DGMS SANKET Statement 7.2 reports a separate CIL total of 37/38/32/46. Its seven listed subsidiaries sum to that printed total; NEC is unlisted. The DGMS–MoC discrepancy is unresolved.

### 2021

MoC 2021–22 Table 4 labels 2021*(Nov) and gives 23/25/55/58; inherited values match all 32 cells. MoC 2022–23 Table 4 repeats the same values, while its Table 2 reports 29/30/73/80 for 2021. This is an internal source-edition conflict; Table 4's caption does not identify 2021 as partial, though the figures match the prior partial table. Later MoC reports (2023–24, 2024–25 and 2025–26) publish 27/29/57/61 for full calendar 2021. DGMS SANKET Statement 8.2 gives 32/34/53/57. The source pages do not explain differences. The inherited candidate should not be treated as a full-year 2021 outcome.

### 2022

The inherited panel cites MoC Annual Report 2022–23. **Twenty-six of 32 candidate cells conflict** with rendered Table 4; six happen to match (BCCL serious accidents, CCL fatal accidents, and the four NEC cells). The actual 2022-up-to-November table lists all eight subsidiaries and sums to 17/19/60/66. The inherited panel sums to 30/29/23/17, so all four candidate totals disagree with the published CIL aggregate. The mismatch is confirmed; its cause (source selection, extraction/transcription, or another assembly issue) is not established from the audited evidence. Later MoC editions report full-year 2022 as 18/20/61/65; DGMS SANKET reports 19/21/66/70. The later-source differences remain unresolved.

### 2023

The candidate matches all 32 cells in MoC Annual Report 2023–24 Table 4. Table 3 separately repeats the year-specific values. The eight subsidiaries sum to the CIL total 26/29/34/45. The 2024–25 and 2025–26 reports repeat these same company values; those repetitions are source-vintage checks, not new observations.

## Aggregate reconciliation

`cil_aggregate_reconciliation.csv` contains **72 rows**: 64 source table sums match the published CIL aggregate arithmetically; 0 do not; 8 are aggregate-only values with no subsidiary sum in that table. The file explicitly retains the 2022–23 Table 2 versus Table 4 2021 aggregate conflict. Ministry tables list all eight subsidiaries. SANKET omits NEC; its displayed aggregate equals the sum of seven listed rows, but that does not demonstrate complete entity coverage. CIL aggregate rows are never treated as subsidiaries.

## Status interpretation and limitations

- `MATCH` means only that the candidate equals one printed source value; it is not adjudication or proof of finality.
- `CONFLICT` preserves both values. No averaging or source precedence is applied.
- `NOT_LISTED_IN_SOURCE` is not numeric zero.
- Ministry notes say calendar-year statistics are subject to DGMS reconciliation. SANKET table pages do not label values provisional/final.
- The 2021 reporting cutoff and internal aggregate conflict, DGMS/MoC differences, and the confirmed 2022 candidate mismatch block an unqualified analysis-ready claim.

## Recommended next action

Keep the original candidate and ledgers unchanged. Before modeling, trace the inherited 2022 cells back to their prior extraction/source assembly, and adopt a versioned source policy that retains MoC and DGMS values as parallel observations where unreconciled. Treat 2021 partial and full-year vintages as separate versions; do not combine CIL aggregate totals with subsidiary rows. A derived modeling panel should be prepared only after those data-governance decisions are documented.

## Deliverables

- `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/subsidiary_2020_2023_source_comparison.csv`
- `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/cil_aggregate_reconciliation.csv`
- `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/source_manifest.csv`
- Source PDFs: `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/sources/`
- Rendered table pages: `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/rendered/`
- This report: `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/subsidiary_2020_2023_source_verification_report.md`
