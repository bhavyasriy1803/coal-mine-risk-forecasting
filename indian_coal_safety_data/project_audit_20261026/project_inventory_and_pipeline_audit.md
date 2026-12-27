# MineSight project inventory and pipeline audit

**Audit date:** 2026-10-26  
**Project:** `/Users/bhavyadavid/Desktop/coal-mine-safety-risk-forecasting`  
**Scope:** Read-only inspection. No model was run and no existing project files were edited. The artifact inventory excludes `.git`, `venv`, `node_modules`, `.pytest_cache`, and `.env` contents; it records **951 project files**. Exact paths, file types, byte sizes, and relevance are in `project_artifact_inventory.csv`.

## Current state in brief

- The project contains an established web application, Python pipeline, raw MSHA files, processed mine-year data, existing model artifacts, Indian source documents and datasets, source extraction outputs, and multiple audit/research reports.
- The active `run_pipeline.py` path is currently **US/MSHA based**, not Indian-only. It loads `data/processed/integrated_mine_year.csv` if present; otherwise it calls `create_integrated_dataset`, which imports MSHA loaders. Running the pipeline writes processed files and model/evaluation artifacts. Do not run it for the Indian thesis until an isolated Indian-only pipeline is designed.
- The existing processed integrated file has **36,505 rows × 59 columns**; a sampled record uses mine ID `100163`, Arkadelphia, Alabama. Featured output has 36,505 rows × 146 columns; forecast output has 4,911 rows × 144 columns. Model metadata reports 23,622 training rows and 2,922 test rows, 2003–2020/2021–2024, and Random Forest as selected. These metadata are evidence of saved artifacts, not independent reproduction of reported performance.
- `ml/preprocessing/data_loader.py` documents and reads MSHA pipe-delimited `Accidents.txt`, `MinesProdYearly.txt`, `Mines.txt`, `Inspections.txt`, and `Violations.txt`. `data_integrator.py` starts from production mine-years and fills missing accident aggregates with zero. That zero rule is supported by the MSHA production roster design; it is not transferable to the Indian mine annexure, which has no verified complete operating-mine roster.
- `ml/features/target_construction.py` builds current-year accident-rate labels using the MSHA/OSHA per-200,000-hours convention and training percentiles. The feature code uses lagged history, but current outcome definitions, denominators, and source population are US-specific.
- `backend/app/main.py` consumes the integrated/featured/forecast data and existing model artifacts. Search found no active imports of the Indian datasets by the pipeline or backend.
- Current `git status --short` reports **50 modified/untracked paths** before this new audit output is considered. This work did not reset or alter them. Treat the existing worktree as valuable; do not clean or reset it.

## Data and source inventory

| Asset | Observed structure / status | Audit interpretation |
|---|---|---|
| `indian_coal_safety_data/expanded_collection/expanded_indian_safety_data.csv` | 155 rows × 19 columns; years 2007–2024 excluding 2012; mixed subsidiary, company, and national labels | Not a uniform panel. Production/workforce missingness and scope labels need review. |
| `indian_coal_safety_data/historical_company_safety/historical_company_safety_2000_2016.csv` | 153 rows × 13 columns; 17 years × 9 entities | Structural panel exists; source conflicts and reference defects remain documented. |
| `indian_coal_safety_data/mine_level/lok_sabha_q181_mine_accidents_2020_2024.csv` | 502 rows × 13 columns; 2020–2024, 5 measures, mine/state/year | Source and file exist. Do not interpret omitted mine-years as zero. |
| `indian_coal_safety_data/indian_coal_safety_data.csv` | 42 rows × 16 columns; mixed national/company records, 2013–2025 | Separate source-derived table; must be re-audited before use. |
| `expanded_collection/star_rating_mine_level.csv` | 1,099 rows × 4 columns, raw text table fragments, selected financial-year lists | Not an accident-outcome panel; raw rows need interpretation and mine identity/year controls. |
| DGMS SANKET | Local PDF and extracted tables; tables show annual coal-mine series for 2013–2022 | Direct PDF inspection shows 2020–2022 fatal/serious accident values agree with Q181 coal-only totals. A project label describing these as “coal+non-coal” should be corrected only after formal source review. |
| Ministry of Coal reports | Local safety chapter PDFs for 2009–10 through 2025–26, plus extracted tables | Multiple report vintages exist; values may be revised; extracted CSVs are leads, not proof of every cell. |
| Mine-level parliamentary source | Original PDF, sample-test files, 502-row extract, extraction report and name-review report exist | Extraction claims are in the report; this audit recomputed annual sums but did not repeat a 502-row visual audit. |
| Historical fatal-event extraction | SANKET PDF/tables exist; exact expected `mine_level/historical_fatal_events/dgms_sanket_extraction_validation_2016_2019.md` and event CSV do not appear in the project | Treat as not completed until files or reproducible evidence are produced. |
| Expansion outputs | Canonical seven files and `_v2` parallel copies exist in `historical_company_safety/expansion_1999_2025/` | Canonical report marks most pre-2024 observations inherited and not individually rechecked. The duplicate parallel set adds avoidable ambiguity; preserve it until a reviewed file-management decision. |

The source ledger for the 2000–2016 panel is byte-identical to that panel in this project state. It is therefore not an independent per-row provenance ledger.

## Reconstructed task status

| Work item | Current evidence | Status |
|---|---|---|
| Indian-only research requirement | User instructions and reports | Established requirement; current code does not comply. |
| Expanded 155-row company/subsidiary/national dataset | CSV, backup and reports present | Exists; mixed granularity; 2012 missing. |
| Mine-level Question 181 extraction | PDF, 502-row CSV, report and test sample exist | Reported complete; annual sums independently checked here, row-by-row PDF validation not reproduced. |
| Mine-name review | Review report identifies 10 flagged rows and advises retaining ambiguous duplicate candidate | Review exists; two same-year Kalyan Khani rows still require event-level resolution. |
| 2000–2016 company data | 153-row file, matching ledger and audit reports exist | Structural coverage exists; official vintage discrepancies and 45 page locator errors remain documented. |
| Historical expansion 1999–2025 | 7 canonical outputs and `_v2` copies exist | Framework exists; only 1999 and selected recent tables directly inspected in that work; much of 2000–2023 inherited. |
| SANKET event extraction 2016–2019 | PDF/extracted tables present, expected validated event CSV/report absent | Not established as completed. |
| Active model pipeline | `run_pipeline.py`, MSHA loaders, integrated data, models and metadata present | Existing US-based pipeline/artifacts; not valid final Indian-only results. |
| Indian-only final model | No Indian dataset loader/integrator wired into active pipeline | Not built; no model should be trained for thesis claims yet. |

## Immediate recommendation

1. Keep the current worktree and existing artifacts intact; do not run `run_pipeline.py` or use the saved US-derived metrics in the thesis.
2. Make the next research milestone a source-vintage audit of company records plus parliamentary/DGMS annual-total reconciliation. Use the discrepancy report below; preserve competing values.
3. Separately define an Indian-only unit/target. Mine-level forecasting requires a documented annual mine roster/operating status and dependable exposure denominator; the current accident-only annexure alone is insufficient for zero-risk labels.
4. Build a separate Indian data path only after those checks. Keep event, mine, subsidiary/company, and national observations in separate tables.
