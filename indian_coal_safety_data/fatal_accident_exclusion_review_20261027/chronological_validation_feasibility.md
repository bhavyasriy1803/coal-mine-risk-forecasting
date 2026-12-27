# Chronological validation feasibility: fatal-accident target review

**Review date:** 2026-10-27  
**Scope of row-level review:** eight CIL subsidiaries × 2010–2016 and 2021–2022 = 72 candidate subsidiary-year fatal-accident observations.  
**Reference data:** existing row-level decision ledger, unresolved list, exclusion log, coverage table, source-selection policy, and cited DGMS/Ministry comparison reports. No new broad source search, downloads, model execution, or data edits were made.

## Executive finding

The reviewed 72 cells classify as: 19 eligible complete-year candidate observations; 10 provisional; 8 partial-year; 27 unresolved conflicts; and 8 confirmed extraction errors. There are 9 additional full-year cross-source-agreement values for 2021–2022 in the cited publications; these are recorded as separate source-only observations and do not make the inherited candidate rows eligible.

Across the complete 1999–2025 candidate panel, after applying only the supported review changes, 118 of 216 subsidiary-year fatal-accident candidate observations meet the current complete-year, non-conflict target screen. By year: 1999: 8, 2000: 8, 2001: 8, 2002: 8, 2003: 8, 2004: 8, 2005: 6, 2006: 7, 2007: 8, 2008: 8, 2009: 8, 2010: 4, 2013: 7, 2014: 3, 2015: 1, 2016: 4, 2018: 2, 2019: 2, 2020: 2, 2023: 8.

**The proposed 1999–2016 training / 2017–2023 testing split is not defensible as a scored chronological evaluation yet.** The training candidate has observations spread over many years but gaps remain; the proposed test period has only 14 eligible cells across seven years, with entire years absent and sparse entity coverage. More crucially, available data are repeated subsidiary aggregates (eight entities), not a large independent sample, and source revisions/status qualifications remain.

## Row-level classification and evidence

| Year | Direct complete-year eligible | Provisional | Partial-year | Unresolved conflict | Extraction error | Separate source-only full-year agreement |
|---:|---:|---:|---:|---:|---:|---:|
| 2010 | 4 | 0 | 0 | 4 | 0 | 0 |
| 2011 | 0 | 2 | 0 | 6 | 0 | 0 |
| 2012 | 0 | 8 | 0 | 0 | 0 | 0 |
| 2013 | 7 | 0 | 0 | 1 | 0 | 0 |
| 2014 | 3 | 0 | 0 | 5 | 0 | 0 |
| 2015 | 1 | 0 | 0 | 7 | 0 | 0 |
| 2016 | 4 | 0 | 0 | 4 | 0 | 0 |
| 2021 | 0 | 0 | 8 | 0 | 0 | 0 |
| 2022 | 0 | 0 | 0 | 0 | 8 | 0 |

### Findings that change or clarify the previous ledger

- **2010:** four candidate values (CCL, MCL, NCL, NEC) agree across the inspected Ministry editions and DGMS Annual Report 2012; four (BCCL, ECL, SECL, WCL) remain source-vintage conflicts. The Ministry 2010–11 report has an internal serious-injury discrepancy (not the fatal-accident target) but its two fatal-accident tables agree. The DGMS visual-review supplement attributes differences to published versions, not table transcription. No conflict is resolved by choosing a preferred publisher.
- **2011:** six subsidiary values conflict between the Ministry 2011–12 table and DGMS Annual Report 2012. CCL and NEC values match, but both publications mark 2011 provisional. The earlier target-eligibility flag for those two is therefore downgraded to provisional; none of 2011 is eligible.
- **2012:** all eight DGMS table values remain provisional. No eligible targets.
- **2013:** BCCL remains conflicting (MoC 9; DGMS 2013 and overlapping DGMS 2014 each 10). The other seven candidate values match both DGMS editions, whose tables do not mark these values provisional. This corrects the prior ledger’s blanket provisional classification, which had carried over the Ministry qualifier despite independent DGMS agreement. These seven are counted as directly source-verified complete-year values; MoC’s provisional vintage remains recorded.
- **2014:** five conflicts remain (BCCL, CCL, ECL, MCL, NCL); NEC, SECL, WCL agree across the candidate Ministry table and DGMS Annual Report 2014 and remain eligible. DGMS Standard Note values, including its provisional label, are preserved in the review CSV.
- **2015:** seven conflicts remain; NEC has an explicit zero in MoC 2017–18 and DGMS Standard Note. DGMS Statistics of Mines does not list NEC; omission was not converted to zero.
- **2016:** BCCL, CCL, ECL and SECL remain conflicted; MCL, NCL, NEC and WCL agree across the inspected Ministry editions and DGMS Standard Note.
- **2021:** all eight inherited candidate values are partial through November. Later full-year source evidence yields three cross-source agreements (NCL 3, SECL 7, WCL 6); four values differ between later Ministry and DGMS (BCCL, CCL, ECL, MCL); NEC is explicitly zero in Ministry editions but unlisted by DGMS. The three agreements remain source-only pending a separately versioned outcome table and status treatment.
- **2022:** all eight inherited candidate outcomes are invalid due the confirmed year-column-to-measure-column mapping error. The up-to-November source table remains partial. Separate full-year sources agree for six subsidiaries (BCCL, ECL, MCL, NCL, SECL, WCL); CCL differs (MoC 2, DGMS 3), and NEC is zero in Ministry editions but unlisted in DGMS. These agreements do not repair the inherited row.

## Coverage distribution across the full candidate panel

Eligible candidate observations by subsidiary: BCCL: 11, CCL: 16, ECL: 13, MCL: 15, NCL: 16, NEC: 20, SECL: 14, WCL: 13.

Eligible candidate observations by year (zero years omitted above): 1999: 8, 2000: 8, 2001: 8, 2002: 8, 2003: 8, 2004: 8, 2005: 6, 2006: 7, 2007: 8, 2008: 8, 2009: 8, 2010: 4, 2011: 0, 2012: 0, 2013: 7, 2014: 3, 2015: 1, 2016: 4, 2017: 0, 2018: 2, 2019: 2, 2020: 2, 2021: 0, 2022: 0, 2023: 8, 2024: 0, 2025: 0.

For the proposed periods, the revised evidence screen yields **104** training-period candidate observations (1999–2016) and **14** testing-period candidate observations (2017–2023). In the latter period, the nonzero coverage is 2018 (2), 2019 (2), 2020 (2), and 2023 (8); 2017, 2021, and 2022 have no eligible inherited candidate target. The 9 source-only agreements from 2021–2022 are not counted as candidate targets and cannot be added without a separately versioned, fully traced derived table.

## Chronological design assessment

- **No random split.** It would leak temporal structure and mask reporting-vintage problems.
- **Training candidate:** 1999–2016 is a possible historical development window only after measure-level verification, provisional handling, source conflicts and predictor availability are resolved. The current panel includes gaps in 2011–2013 and incomplete entity-year coverage.
- **Test candidate:** 2017–2023 is not presently a reliable held-out period: eligible targets are concentrated in four years, and none are available in 2017, 2021 or 2022 from the inherited candidate. A 2023-only evaluation could be an exploratory one-year holdout, not a stable estimate of generalization.
- **2024–2025:** continue to hold out as previously planned until full-year status and revisions are verified. Do not infer complete-year outcomes from through-November or through-March values.
- **Unit/independence:** eight subsidiaries over time are repeated observations, with CIL totals overlapping those same subsidiaries. Do not append CIL aggregates as extra observations. A small number of subsidiary sequences constrains model complexity and uncertainty estimates.
- **Predictors:** the outcome count alone is insufficient. Need source-traceable predictors available before each forecast year, stable subsidiary identity, exposure variables if rates/risk are claimed, explicit target/horizon, and prespecified baselines. No predictor set or model was evaluated here.

## Remaining blockers

1. Obtain official correction/reconciliation for conflicts in 2010, 2011, 2013 BCCL, 2014, 2015 and 2016; otherwise retain parallel source vintages and exclude conflicts from a single-valued primary score.
2. Independently derive 2021 and 2022 full-year outcomes in a new versioned table only after documenting status/definition comparability. Keep the inherited 2021 partial and 2022 mis-mapped values untouched; retain 2022 up-to-November values as partial.
3. Directly verify target cells across all included years and entity-year keys; clarify provisional versus unqualified treatment under the source-selection policy.
4. Establish complete pre-period predictors and suitable exposure (workforce/person-hours/production) before claiming risk rather than count forecasting.
5. Redesign temporal evaluation around contiguous years with adequate per-entity coverage, or explicitly limit claims to exploratory evaluation. Do not assume the 2017–2023 holdout is suitable.

## Provenance and preservation

The three CSVs in this folder retain each reviewed candidate value, all recorded source vintages/locators/statuses, the revised review classification, and the 2021–2022 source-only agreements. `fatal_accident_coverage_by_year.csv` and `fatal_accident_coverage_by_subsidiary.csv` summarize all 216 candidate subsidiary-year keys from 1999–2025. CIL aggregate rows are not included. Existing datasets, ledgers, reports, application code and models were not modified; no model or project pipeline was run.
