# CIL subsidiary safety source verification: 2017–2019

**Audit date:** 2026-10-27  
**Project:** MineSight, Indian coal-safety forecasting  
**Scope:** 8 CIL subsidiaries × 2017–2019 × four measures, compared with each relevant official source edition. Candidate data and prior audits were read-only.

## Executive result

The inherited candidate panel contains 24 expected subsidiary-year rows and 96 measure cells. The comparison ledger contains **352 rows**: 308 numeric source cells and 32 explicit source-unreported cells. Across numeric source cells, **184 match** and **124 conflict** with the inherited candidate. These are source-edition comparisons, not independent accident observations. The candidate/source-observation ledger values match in 96/96 scoped measure cells. No candidate value was changed.

## Existing inputs inspected

- Candidate panel: `indian_coal_safety_data/historical_expansion_20261026/B_cil_subsidiary_candidate_1999_2025.csv`; 216 rows / 12 columns. Fields: `reporting_year, entity_name, entity_level, fatal_accidents, fatalities, serious_accidents, serious_injuries, selected_source_id, selection_reason, reconciliation_status, provisional_or_final, known_coverage_limitations`.

- Source-observation ledger: `indian_coal_safety_data/historical_expansion_20261026/B_subsidiary_source_observations_1999_2025.csv`; 252 rows / 25 columns. It includes source IDs/vintages, entity and measure values, production/exposure fields, reporting status, page/table locators, URL, verification status, revisions and limitations.

- Read prior verification reports and comparison-ledger schemas in `subsidiary_source_verification_1999_2004_20261027/`, `subsidiary_source_verification_2005_2008_20261026/`, `subsidiary_source_verification_2005_2006_dgms_vintage_20261027/`, and `subsidiary_source_verification_2013_2016_20261027/`. No audit-specific verification scripts were present in those folders; the candidate builder was not executed. No prior audit CSV/report was edited.

## Sources opened and visually inspected

Rendered table pages were visually checked for headings, year columns, company names, all four measures, aggregate row and footnotes. The DGMS pages were checked for full table rows and provisional notes.

- **Ministry of Coal Annual Report 2017-18, Chapter 11, Table 4** — [https://coal.gov.in/sites/default/files/2019-11/chap11AnnualReport1718en.pdf](https://coal.gov.in/sites/default/files/2019-11/chap11AnnualReport1718en.pdf); table Table 4/company-wise table; printed page 89 (year-specific table), 90 (repeated multi-year Table 4); PDF page(s) 4, 5. Local copy: `sources/MoC_AR_2017-18_safety_ch8_1.pdf`. The year-specific company table notes calendar-year reporting and figures since 2016 subject to DGMS reconciliation; the 2017 data are explicitly described as up to November. Do not treat as full-year final. SHA-256 is recorded in `source_manifest.csv`.

- **Ministry of Coal Annual Report 2018-19, Chapter 11, company-wise table** — [https://coal.gov.in/sites/default/files/2019-11/chap11AnnualReport1819en.pdf](https://coal.gov.in/sites/default/files/2019-11/chap11AnnualReport1819en.pdf); table Table 4/company-wise table; printed page 93 (2018 year-specific table), 94 (2016-2018 comparison table); PDF page(s) 5, 6. Local copy: `sources/MoC_AR_2018-19_safety_ch8_1.pdf`. The year-specific page notes calendar-year reporting and figures subject to DGMS reconciliation. DGMS Standard Note marks 2017-2018 provisional; 2018 through 31.12.2018. SHA-256 is recorded in `source_manifest.csv`.

- **Ministry of Coal Annual Report 2019-20, Chapter 11, Table 4** — [https://coal.gov.in/sites/default/files/2020-09/Chapter11-en.pdf](https://coal.gov.in/sites/default/files/2020-09/Chapter11-en.pdf); table Table 4/company-wise table; printed page 108; PDF page(s) 10. Local copy: `sources/MoC_AR_2019-20_safety_ch8_1.pdf`. Table 4 covers calendar years 2017-2019. Note under Table 3 states statistics are maintained calendar-year-wise in conformity with DGMS practice and figures are subject to reconciliation with DGMS; finality is not explicitly stated. SHA-256 is recorded in `source_manifest.csv`.

- **DGMS, SANKET: Statistical Analysis & Numbers: Key Evaluation of Trends in Coal Mine Accidents 2016-2022** — [https://dgms.gov.in/writereaddata/UploadFile/sanket0404_2024.pdf](https://dgms.gov.in/writereaddata/UploadFile/sanket0404_2024.pdf); table Statements 4.2, 5.2, 6.2; printed page 74 (2017), 113 (2018), 152 (2019); PDF page(s) 88, 127, 166. Local copy: `sources/DGMS_SANKET_Coal_Accidents_2016-2022.pdf`. Company tables are labeled by calendar year; these pages do not mark the observations provisional or final. Publication date/issue date not printed on the statements. SHA-256 is recorded in `source_manifest.csv`.

- **DGMS Standard Note as on 01.01.2019, Tables 17 and 18** — [https://www.dgms.gov.in/writereaddata/UploadFile/Standard2019.pdf](https://www.dgms.gov.in/writereaddata/UploadFile/Standard2019.pdf); table Tables 17–18; printed page not printed/visible on table leaf; PDF page(s) 75 (Table 17); 76 (Table 18). Local copy: `sources/DGMS_Standard_Note_2019-01-01.pdf`. DGMS footnote: 2017-2018 data provisional; 2018 figures up to 31.12.2018. SHA-256 is recorded in `source_manifest.csv`.

### Visual page review files

- `rendered/moc_2017_18_context.png`: Annual Report 2017–18 year-specific company table, printed p.89/PDF p.4. It labels all four measures and says 2017 is up to November; calendar-year values since 2016 are subject to DGMS reconciliation. `rendered/moc_2017_18.png` is the repeated multi-year Table 4 on printed p.90/PDF p.5.
- `rendered/moc_2018_19_context.png`: Annual Report 2018–19 year-specific 2018 company table, printed p.93/PDF p.5, with explicit measure labels and a calendar-year/DGMS-reconciliation note. `rendered/moc_2018_19.png` is the 2016–2018 comparison table on printed p.94/PDF p.6; its final heading is duplicated.
- `rendered/moc_2019_20_table4.png`: Annual Report 2019–20 Table 4, printed p.108/PDF p.10, clearly labels all four measures.
- `rendered/dgms_2019-75.png` and `rendered/dgms_2019-76.png`: Standard Note Tables 17–18, PDF pp.75–76; footnotes identify provisional figures for 2017–2018 and 2018 through 31.12.2018.
- `rendered/dgms_sanket_statement4_2_2017.png`, `rendered/dgms_sanket_statement5_2_2018.png`, `rendered/dgms_sanket_statement6_2_2019.png`: SANKET company statements, printed pp.74, 113, 152 / PDF pp.88, 127, 166.

## Count and status summary

| Category | Rows/cells |
|---|---:|
| Candidate subsidiary-year rows | 24 |
| Candidate measure cells | 96 |
| Comparison ledger rows | 352 |
| Numeric source-value cells | 308 |
| Matches candidate | 184 |
| Conflicts with candidate | 124 |
| Measures not reported by source | 32 |
| Subsidiary cells not listed in SANKET | 12 |
| Not-reported/unlisted source cells (incomplete evidence) | 44 |
| Duplicate comparison keys | 0 |

| Source edition | Rows | Matches | Conflicts | Not reported | Not listed |
|---|---:|---:|---:|---:|---:|
| MoC_AR_2017-18 | 32 | 32 | 0 | 0 | 0 |
| MoC_AR_2018-19 | 64 | 50 | 14 | 0 | 0 |
| MoC_AR_2019-20 | 96 | 82 | 14 | 0 | 0 |
| DGMS_SANKET_2024 | 96 | 13 | 71 | 0 | 12 |
| DGMS_Standard_Note_2019 | 64 | 7 | 25 | 32 | 0 |

## Results by year

| Year | Ledger rows | Numeric source values | Match | Conflict | Not reported | Not listed |
|---:|---:|---:|---:|---:|---:|
| 2017 | 160 | 140 | 76 | 64 | 16 | 4 |
| 2018 | 128 | 108 | 74 | 34 | 16 | 4 |
| 2019 | 64 | 60 | 34 | 26 | 0 | 4 |

### Results by year and measure

Each count is a comparison cell across source editions; repeated editions are not separate accident observations.

| Year | Measure | Numeric source cells | Match | Conflict | Not reported | Not listed |
|---:|---|---:|---:|---:|---:|---:|
| 2017 | fatal_accidents | 39 | 25 | 14 | 0 | 1 |
| 2017 | fatalities | 31 | 23 | 8 | 8 | 1 |
| 2017 | serious_accidents | 39 | 15 | 24 | 0 | 1 |
| 2017 | serious_injuries | 31 | 13 | 18 | 8 | 1 |
| 2018 | fatal_accidents | 31 | 21 | 10 | 0 | 1 |
| 2018 | fatalities | 23 | 19 | 4 | 8 | 1 |
| 2018 | serious_accidents | 31 | 17 | 14 | 0 | 1 |
| 2018 | serious_injuries | 23 | 17 | 6 | 8 | 1 |
| 2019 | fatal_accidents | 15 | 9 | 6 | 0 | 1 |
| 2019 | fatalities | 15 | 9 | 6 | 0 | 1 |
| 2019 | serious_accidents | 15 | 8 | 7 | 0 | 1 |
| 2019 | serious_injuries | 15 | 8 | 7 | 0 | 1 |

### Results by subsidiary

| Subsidiary | Match | Conflict | Not reported | Not listed |
|---|---:|---:|---:|---:|
| BCCL | 27 | 13 | 4 | 0 |
| CCL | 28 | 12 | 4 | 0 |
| ECL | 22 | 18 | 4 | 0 |
| MCL | 19 | 21 | 4 | 0 |
| NCL | 20 | 20 | 4 | 0 |
| NEC | 28 | 0 | 4 | 12 |
| SECL | 20 | 20 | 4 | 0 |
| WCL | 20 | 20 | 4 | 0 |

## Source-vintage discrepancies and interpretation

The 2017–18 Ministry year-specific table explicitly presents the 2017 figures as up to November; it is not a full-year observation. The 2017–18 Ministry edition differs from later Ministry editions on multiple 2017 subsidiary counts. The 2018–19 and 2019–20 Ministry tables agree for 2017 and 2018; 2019 is in the 2019–20 report only. No official correction or reconciliation located in this scope explains the earlier-to-later changes. Preserve both editions; the comparisons do not establish whether this reflects revision, reporting cutoff, or another cause.

DGMS SANKET is a further distinct DGMS source vintage for all four measures across 2017–2019; it differs from both Ministry editions and, in several cells, the inherited candidate. NEC is not listed in its company tables, so these cells remain unlisted rather than zero. DGMS Standard Note is another distinct provisional source series and differs from the Ministry and SANKET figures for multiple subsidiary 2017–2018 fatal-accident and serious-accident counts. Its note explicitly says these years are provisional. It reports no subsidiary fatalities or serious-injury values, so those 32 source cells are `NOT_REPORTED_IN_SOURCE`, not zero. No cause can be assigned from the pages inspected.

The two 2017–18/2018–19 Ministry tables label the last count group “Serious Accidents” again. The associated rate group is labelled “Serious Injuries Rate”, while the 2019–20 table explicitly labels the count group “Serious injuries”. The ledger preserves this heading caveat and maps the final count block to `serious_injuries`; do not regard the duplicated headings as independent confirmation of the measure definition.

## Cell-level conflicts

The following 124 numeric source cells differ from the inherited candidate. These are comparisons, not adjudicated errors; source-vintage discrepancies remain unresolved.

| Year | Subsidiary | Measure | Candidate | Source value | Source edition | Table/page |
|---:|---|---|---:|---:|---|---|
| 2017 | CCL | serious_accidents | 3 | 5 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | CCL | serious_injuries | 3 | 5 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | ECL | serious_accidents | 18 | 20 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | ECL | serious_injuries | 18 | 20 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | MCL | fatal_accidents | 4 | 5 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | MCL | fatalities | 4 | 5 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | MCL | serious_accidents | 5 | 6 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | MCL | serious_injuries | 5 | 6 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | NCL | serious_accidents | 9 | 10 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | NCL | serious_injuries | 9 | 10 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | SECL | serious_accidents | 29 | 36 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | SECL | serious_injuries | 29 | 36 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | WCL | serious_accidents | 11 | 18 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | WCL | serious_injuries | 11 | 18 | MoC_AR_2018-19 | Company-wise Accident Statistics during 2016 to 2018, printed p.94, PDF p.6 |
| 2017 | CCL | serious_accidents | 3 | 5 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | CCL | serious_injuries | 3 | 5 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | ECL | serious_accidents | 18 | 20 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | ECL | serious_injuries | 18 | 20 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | MCL | fatal_accidents | 4 | 5 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | MCL | fatalities | 4 | 5 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | MCL | serious_accidents | 5 | 6 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | MCL | serious_injuries | 5 | 6 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | NCL | serious_accidents | 9 | 10 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | NCL | serious_injuries | 9 | 10 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | SECL | serious_accidents | 29 | 36 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | SECL | serious_injuries | 29 | 36 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | WCL | serious_accidents | 11 | 18 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | WCL | serious_injuries | 11 | 18 | MoC_AR_2019-20 | Table 4, printed p.108, PDF p.10 |
| 2017 | BCCL | serious_accidents | 13 | 5 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2017 | CCL | fatal_accidents | 5 | 7 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2017 | ECL | fatal_accidents | 9 | 10 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2017 | ECL | serious_accidents | 18 | 6 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2017 | MCL | fatal_accidents | 4 | 5 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2017 | MCL | serious_accidents | 5 | 2 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2017 | NCL | fatal_accidents | 3 | 4 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2017 | NCL | serious_accidents | 9 | 6 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2017 | SECL | fatal_accidents | 7 | 8 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2017 | SECL | serious_accidents | 29 | 10 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2017 | WCL | fatal_accidents | 3 | 5 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2017 | WCL | serious_accidents | 11 | 8 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2018 | BCCL | fatal_accidents | 2 | 3 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2018 | BCCL | serious_accidents | 7 | 6 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2018 | CCL | serious_accidents | 9 | 5 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2018 | ECL | fatal_accidents | 1 | 3 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2018 | ECL | serious_accidents | 24 | 9 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2018 | MCL | fatal_accidents | 8 | 9 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2018 | MCL | serious_accidents | 4 | 2 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2018 | NCL | fatal_accidents | 3 | 4 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2018 | NCL | serious_accidents | 8 | 7 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2018 | SECL | fatal_accidents | 12 | 14 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2018 | SECL | serious_accidents | 18 | 9 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2018 | WCL | fatal_accidents | 2 | 5 | DGMS_Standard_Note_2019 | Table 17, printed p.not printed/visible on table leaf, PDF p.75 |
| 2018 | WCL | serious_accidents | 17 | 13 | DGMS_Standard_Note_2019 | Table 18, printed p.not printed/visible on table leaf, PDF p.76 |
| 2017 | BCCL | serious_accidents | 13 | 5 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | BCCL | serious_injuries | 13 | 5 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | CCL | fatal_accidents | 5 | 7 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | CCL | fatalities | 6 | 8 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | ECL | fatal_accidents | 9 | 10 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | ECL | fatalities | 9 | 10 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | ECL | serious_accidents | 18 | 6 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | ECL | serious_injuries | 18 | 6 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | MCL | fatal_accidents | 4 | 5 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | MCL | fatalities | 4 | 5 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | MCL | serious_accidents | 5 | 2 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | MCL | serious_injuries | 5 | 2 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | NCL | fatal_accidents | 3 | 4 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | NCL | fatalities | 3 | 4 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | NCL | serious_accidents | 9 | 6 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | NCL | serious_injuries | 9 | 6 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | SECL | fatal_accidents | 7 | 8 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | SECL | fatalities | 9 | 10 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | SECL | serious_accidents | 29 | 11 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | SECL | serious_injuries | 29 | 11 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | WCL | fatal_accidents | 3 | 5 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | WCL | fatalities | 3 | 6 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | WCL | serious_accidents | 11 | 8 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2017 | WCL | serious_injuries | 11 | 8 | DGMS_SANKET_2024 | Statement 4.2, printed p.74, PDF p.88 |
| 2018 | BCCL | fatal_accidents | 2 | 4 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | BCCL | fatalities | 2 | 6 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | BCCL | serious_accidents | 7 | 6 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | BCCL | serious_injuries | 7 | 6 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | CCL | serious_accidents | 9 | 5 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | CCL | serious_injuries | 16 | 13 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | ECL | serious_accidents | 24 | 9 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | ECL | serious_injuries | 25 | 10 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | MCL | serious_accidents | 4 | 2 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | NCL | fatal_accidents | 3 | 4 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | NCL | fatalities | 3 | 4 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | NCL | serious_accidents | 8 | 7 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | NCL | serious_injuries | 8 | 7 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | SECL | fatal_accidents | 12 | 13 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | SECL | fatalities | 15 | 16 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | SECL | serious_accidents | 18 | 12 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | SECL | serious_injuries | 19 | 14 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | WCL | fatal_accidents | 2 | 3 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | WCL | fatalities | 5 | 6 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | WCL | serious_accidents | 17 | 14 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2018 | WCL | serious_injuries | 17 | 14 | DGMS_SANKET_2024 | Statement 5.2, printed p.113, PDF p.127 |
| 2019 | BCCL | fatal_accidents | 6 | 7 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | BCCL | fatalities | 6 | 7 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | BCCL | serious_accidents | 10 | 4 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | BCCL | serious_injuries | 12 | 8 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | CCL | serious_accidents | 4 | 1 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | CCL | serious_injuries | 4 | 1 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | ECL | fatal_accidents | 7 | 8 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | ECL | fatalities | 7 | 8 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | ECL | serious_accidents | 18 | 11 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | ECL | serious_injuries | 18 | 15 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | MCL | fatal_accidents | 5 | 7 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | MCL | fatalities | 8 | 10 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | MCL | serious_accidents | 4 | 2 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | MCL | serious_injuries | 4 | 2 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | NCL | fatal_accidents | 2 | 3 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | NCL | fatalities | 2 | 3 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | NCL | serious_accidents | 12 | 2 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | NCL | serious_injuries | 12 | 3 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | SECL | fatal_accidents | 6 | 7 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | SECL | fatalities | 7 | 8 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | SECL | serious_accidents | 22 | 14 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | SECL | serious_injuries | 23 | 14 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | WCL | fatal_accidents | 2 | 3 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | WCL | fatalities | 2 | 4 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | WCL | serious_accidents | 16 | 14 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |
| 2019 | WCL | serious_injuries | 17 | 15 | DGMS_SANKET_2024 | Statement 6.2, printed p.152, PDF p.166 |

## CIL aggregate reconciliation

The separate `cil_aggregate_reconciliation.csv` contains 40 source-edition/year/measure checks. All 28 complete-coverage checks match the same-edition CIL aggregate. The 12 SANKET listed-row sums equal its aggregate, but NEC is not listed; those checks cannot establish a complete eight-subsidiary reconciliation. For MoC, this is 4 checks in 2017–18, 8 checks across 2017–2018 in 2018–19, and 12 checks in 2017–2019 in 2019–20. DGMS Standard Note contributes fatal-accident and serious-accident checks for 2017 and 2018. SANKET contributes four measures for each year, with only seven subsidiaries listed. The aggregate row was used only as a control and is not in the subsidiary comparison ledger. Reconciliation confirms internal addition within each publication, not the correctness or equivalence of source vintages.

## Discrepancy details

Every mismatch is preserved at cell level in the comparison CSV with candidate and source values. To locate them, filter `comparison_status=CONFLICT`; source edition, year, subsidiary, measure, table and page identify each comparison. In particular, the MoC 2017–18 table has 2017 aggregates 33/36/88/88, while later MoC editions publish 34/37/108/108; both editions reconcile internally to their subsidiary rows. DGMS Standard Note publishes CIL fatal-accident/serious-accident aggregates of 41/40 for 2017 and 43/51 for 2018; each reconciles to the eight listed subsidiary rows. SANKET publishes CIL aggregates 41/45/41/41 (2017), 38/50/55/68 (2018), and 37/42/48/58 (2019). The seven listed rows sum to each CIL aggregate, but NEC is absent, so eight-subsidiary coverage is incomplete. These aggregate values differ from Ministry editions.

## Validation of new artifacts

- CSV reopened after writing: 352 comparison rows; 40 aggregate rows.
- Required subsidiary coverage: all 8 codes; years 2017, 2018, 2019; four separate measures.
- Candidate rows read: 24; candidate ledger rows joined: 24; candidate values and source-observation-ledger values agree in 96/96 cells.
- Unique comparison grain `(reporting_year, subsidiary_code, measure, source_edition)`: 352/352; duplicate keys: 0.
- Numeric zero has representation `numeric_zero`; source-unreported values have blank numeric value and representation `not_reported`; SANKET omissions have representation `not_listed`. No missing source cells were filled with zero.
- No CIL aggregate appears as a subsidiary row. Aggregate controls are in a separate file. SANKET omits NEC; its missing company cells are `NOT_LISTED_IN_SOURCE`, not zero.
- All source PDFs in the new `sources/` folder are listed with byte count and SHA-256 in `source_manifest.csv`. Copies were made from existing local official-source PDFs; originals were not modified.

## Limits and next steps

- The source edition differences remain unresolved; there is no preferred value established here. Seek a DGMS/CIL correction or source return for the affected years, especially 2017–2018.
- Ministry Annual Report 2017–18 narrative describes the 2017 improvement through November; its Table 4 does not state a cutoff. Treat its full-year status as uncertain.
- DGMS Standard Note explicitly marks 2017–2018 provisional. It lacks fatality and serious-injury measures and does not cover 2019 in Tables 17–18.
- Candidate values are inherited project values. A match establishes agreement with that printed table cell, not independent validity of the underlying return.
- Next period: verify **2020–2023** against annual Ministry/DGMS versions, continuing source-vintage comparison; 2017–2019 now have cell-level comparisons but still have unresolved cross-publication conflicts. Do not claim all years or all measures are resolved.

## Files and preservation

New files: `subsidiary_2017_2019_source_comparison.csv`, `cil_aggregate_reconciliation.csv`, `source_manifest.csv`, this report, copied official PDFs in `sources/`, and visual review images in `rendered/`. Existing candidate data, provenance ledgers, previous audits, application files, models, and Git state were not intentionally modified. No model was trained or evaluated.
