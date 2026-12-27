# Fatal-accident target table v1 build report

**Build date:** 2026-10-27  
**Target:** complete-calendar-year fatal-accident count by CIL subsidiary.  
**Policy:** `indian_coal_safety_data/model_readiness_review_20261027/source_selection_policy.md`.

## Result

The eligible view contains **110 subsidiary-year outcomes**, one per unique subsidiary-year. It uses inherited candidates that meet the reviewed evidence criteria, removes matching but provisional 2011 values, admits seven 2013 values supported by two DGMS editions, and excludes 2023 values marked subject to DGMS reconciliation. The 2021–2022 reconstruction contributes **zero** eligible outcomes: agreement alone does not satisfy the policy while publication status remains qualified or unstated.

The CSV contains only fatal-accident counts. CIL aggregates, source-only observations, partial-year values, provisional/reconciliation-dependent values, unresolved conflicts, confirmed extraction errors and unlisted values are excluded.

## Coverage

- By year: 1999: 8, 2000: 8, 2001: 8, 2002: 8, 2003: 8, 2004: 8, 2005: 6, 2006: 7, 2007: 8, 2008: 8, 2009: 8, 2010: 4, 2013: 7, 2014: 3, 2015: 1, 2016: 4, 2018: 2, 2019: 2, 2020: 2.
- By subsidiary: BCCL: 10, CCL: 15, ECL: 12, MCL: 14, NCL: 15, NEC: 19, SECL: 13, WCL: 12.
- Complete eight-subsidiary coverage: 1999, 2000, 2001, 2002, 2003, 2004, 2007, 2008, 2009.
- Incomplete positive coverage: 2005 (6/8), 2006 (7/8), 2010 (4/8), 2013 (7/8), 2014 (3/8), 2015 (1/8), 2016 (4/8), 2018 (2/8), 2019 (2/8), 2020 (2/8).
- No eligible outcomes: 2011, 2012, 2017, 2021, 2022, 2023, 2024, 2025.
- Uncovered keys are not interpreted as zero accidents.

## 2021–2022 reconstruction decision

The reconstruction found nine full-year numerical agreements: 2021 NCL 3, SECL 7, WCL 6; 2022 BCCL 4, ECL 2, MCL 0, NCL 1, SECL 8, WCL 1. All nine are excluded from this eligible view. Ministry editions state that statistics are subject to DGMS reconciliation; SANKET does not state final/provisional status. The policy says a reconciliation qualification does not prove reconciliation occurred and “not stated” is not final. No official correction or reconciliation appears in reviewed evidence.

Other 2021–2022: four unresolved 2021 full-year disagreements; one unresolved 2022 disagreement (CCL); NEC is not listed in DGMS for either year. Partial candidate values (2021) and the 2022 mapped-error values are not used.

## Other important exclusions

- **2023:** all eight candidate values are excluded because the available Ministry tables carry the subject-to-reconciliation qualification and no DGMS 2023 reconciliation is documented.
- **2011:** six source conflicts remain; CCL and NEC match numerically but are explicitly provisional.
- **2012:** all eight DGMS values are explicitly provisional.
- **2013:** BCCL conflict remains excluded; seven candidate values match DGMS Annual Reports 2013 and 2014, whose tables do not mark those values provisional. Ministry provisional values remain in provenance.
- **2014–2016:** only previously reviewed nonconflicting observations are included.
- **2017 and 2025:** the inherited rows are partial-year and excluded; **2024** remains period-unverified in the reviewed evidence. These are not zero-outcome years.

## Chronological evaluation

The proposed 2017–2023 test window contains **6** eligible outcomes in 2018, 2019, 2020. It has observations only in 2018–2020, two per year (six total). The span is contiguous but has incomplete entity coverage and is not adequate for a robust temporal test across eight subsidiaries. No contiguous test period with adequate coverage is established.

## Validation and safeguards

- Target rows: 110; unique entity-year keys: 110; duplicate keys: 0.
- All values are nonnegative integers; target measure is `fatal_accidents` only.
- Each outcome retains edition, reporting period, source status, table/page, URL, local path and source-evidence JSON.
- Candidate panel keys accounted for: 216; eligible: 110; excluded: 106 (48 conflicts, 24 partial-year, 10 provisional, 8 subject to reconciliation, 8 confirmed lineage errors, 8 period-unverified). CIL aggregates are not included.
- No original data, report, source file, code, dashboard or model output was modified. No pipeline or model was run.

## Remaining blockers

Resolve source qualifications/conflicts before considering the 2021–2022 agreements; verify all included provenance, especially source-vintage issues; establish pre-year predictors and exposure; and choose a test window with adequate contiguous coverage before training/evaluation.
