# Temporal-validation readiness assessment

## Proposed split

The proposal is to train on 1999–2016, test on 2017–2023, and hold out 2024–2025 pending period/revision review. This is **conceptually preferable to random splitting**, because future calendar years remain out of training and all subsidiaries from a year can be kept together. In the current files, however, it is **not yet empirically defensible** as a reported validation result.

## Readiness by period

| Period | Available evidence | Current readiness |
|---|---|---|
| 1999 | DGMS AR 2006 Tables 2.8–2.9; 9 entity rows directly transcribed and reconciled in the expansion report; one CIL + 8 subsidiaries. | Source basis is strongest for the first year, but confirm source availability date before treating as a lag feature. |
| 2000–2016 | A has a full 17×9 grid. Its audit documents 612/612 outcome cells matching cited tables, while identifying 29 rows in vintage/reconciliation groups, 45 wrong printed page locators, provisional status defects, and 2005 CIL/subsidiary mismatch. | Candidate training period, but target-specific conflicts must be resolved or excluded and source/page metadata corrected in a versioned derived view. A and B are duplicates, not extra training rows. |
| 2017–2023 | B and D contain eight subsidiary rows/year; expansion report explicitly says inherited from project extraction and individual primary table pages remain to be rechecked. 56 test subsidiary-year rows in B. | Not ready as test labels until every selected year/entity/value is checked against the exact primary table and period/status. |
| 2024–2025 | Q181 mine data labels 2024 provisional; B company file has partial-period status for 8 subsidiary rows each year; Ministry/company vintages differ. 2025 national/CIL figures also provisional or cutoff-limited. | Keep fully out of training and primary test until full-year publication, revision state, and entity totals are reconciled. |

## Leakage-safe protocol after verification

1. Choose subsidiary-level fatal-accident count as primary target; keep CIL aggregate and national/mine rows out of fitted observations.
2. Define a forecast origin for every target year. A prior calendar-year outcome is a permissible feature only if its source was published before that origin. Record publication dates and source vintage; do not use later revised figures as if known then.
3. Use target years 2000–2016 for initial training only after disputed years are resolved or excluded. 1999 can provide a historical lag for 2000 but is not itself a supervised target with a prior-year lag.
4. Verify 2017–2023 source tables and use them as chronological evaluation years. At each fold, fit on prior years only and predict the next year. Hold out all eight subsidiaries together by year, so a shared year-level shock cannot leak across train and test.
5. Report each yearly fold, subsidiary-level errors, pooled error, and baseline comparisons. Seven test years × eight subsidiaries gives at most 56 errors but only seven temporal folds; uncertainty remains high. Do not shuffle rows or split subsidiaries randomly.
6. Keep 2024–2025 as a later untouched evaluation set only after complete annual outcomes are published and reconciled. If the source remains partial or conflicting, label the test unavailable rather than filling it.

## Required changes to the proposal

No year-boundary change is justified yet. Keep 1999–2016 / 2017–2023 as a **candidate** split, but treat the 2017–2023 period as provisional until source verification is complete. The key required change is the evaluation unit: split by calendar year and keep CIL outside the subsidiary panel. Exclude or resolve 2010–2011 and 2015 in training, and handle 2005 serious accident / 2016 fatalities only for those alternative targets. For fatal accidents, a conservative screen withholds all subsidiaries in 2010, 2011 and 2015.

If independent re-verification cannot be completed for the seven test years, do not claim temporal validation. Use a shorter verified backtest for development only, and report that generalization evidence is insufficient.
