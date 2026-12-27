# Indian-only source-of-truth plan for MineSight

**Purpose:** govern Indian coal-safety evidence for future analysis while preserving disagreements and avoiding false completeness. This plan does not select one permanent “correct” value for all years and does not authorize merging, training or further extraction.

## 1. Treat each publication as an immutable observation

Keep an append-only source-observation ledger. A row represents one value as published in one source vintage, not an assertion that it is the final truth. At minimum record:

- `source_id`, issuing body, exact document title, publication date/year, official URL, local source path and SHA-256;
- printed page and PDF page, table/annexure/statement, extraction method, reviewer and verification date;
- reference year, reporting-period start/end, calendar-year versus financial-year basis, geographic scope, unit/aggregation level, entity label exactly as printed and any documented normalized identity;
- each measure in a separate field, its unit and source definition;
- reported / provisional / partial-year / revised / unknown status exactly as stated;
- transcription confidence, validation performed, footnotes, limitations and a link to any conflicting source observation.

Never overwrite an earlier publication row when a later report changes a value. A later source is a new vintage, with an explicit `supersedes_or_compares_to` relationship if the source itself supports it. A correction should be documented in a new decision/addendum record; preserve the original file and original citation.

## 2. Maintain separate observation-level products

Do not stack these levels as if they were independent samples:

- **Mine-year outcomes:** e.g. Lok Sabha Q181 2020–2024 named mine/state rows, five measures, 2024 provisional. This source does not establish a complete mine roster.
- **Accident-event records:** individual fatal-event narratives/findings. These are selected event records, not a complete census of all mine-year accidents or serious injuries.
- **Subsidiary/company-year statistics:** ECL, BCCL, CCL, NCL, WCL, SECL, MCL and NEC observations. Keep the CIL corporate aggregate in a distinct level.
- **CIL aggregate:** use for comparison with the sum of its eight subsidiaries, not as an additional subsidiary observation. Preserve any arithmetic mismatch exactly as published and flag it.
- **National/state totals:** aggregate outcome series; useful for national or state time trends and validation, not as additional mine or company observations.
- **Context/exposure datasets:** production, workforce, mine roster, mine type, star ratings and safety causes each have their own unit, period and completeness. They are not interchangeable accident outcomes.

A future analysis view must specify one target unit and include only rows at that unit. Aggregates can validate subordinate sums only when the source scope, period, mine universe, and definitions align.

## 3. Keep conflicts visible and source-vintage specific

For 2005, 2010, 2011, 2015, 2016, 2024 and 2025, preserve every competing figure with exact source locator, cutoff, status, measure definition and prior audit finding. Do not average values, copy a later number over an earlier one, or mark a conflict resolved solely because one source is newer.

For example, the project currently records: the 2005 CIL serious-accident/subsidiary-sum one-count mismatch; 2010 and 2011 DGMS–MoC differences; competing 2015 CIL totals; 2016 fatalities 56 versus 61; the 2024 CIL discrepancy (expanded dataset 17/19/26/32 versus Ministry values 22/24/28/34 through November and 22/25/31/37 in a later full-year comparator); the 2024 national Q181 provisional value 42/53 versus a later parliamentary value 38/49; and uncertain 2025 CIL status/cutoff. The discrepancy register is the working index.

A conflict may be resolved only by a documented finding such as an official corrigendum, explicit revised figure, confirmed reporting-period distinction, or demonstrable transcription error verified against the rendered source. If the basis is not established, status remains `unresolved`; analyses must either exclude the affected comparison, run source-vintage sensitivity analyses, or state a predeclared selection rule.

## 4. Missing records are not zero

Use distinct states for `observed_nonzero`, `explicit_zero`, `not_reported`, `not_in_source`, `not_applicable`, `unknown_completeness`, and `unresolved`. A blank or absent row means “not observed in this source,” never zero by default.

Only encode zero when the source explicitly reports zero for the entity and period, or when a verified complete roster covers that entity-period and a source rule explicitly treats omitted events as zero. The current Q181 annexure does not establish all operating mines are listed; it cannot turn absent mine-year rows into zero outcomes. Preserve row-level source completeness claims and never infer them from total reconciliation alone.

## 5. Distinguish the measures and denominators

Keep fatal accidents, fatalities, serious accidents, serious injuries associated with fatal accidents, and serious injuries associated with serious accidents in separate fields where the source reports them. Do not assume injury fields are mutually exclusive or sum them without checking definitions. Some DGMS national series state that seriously injured persons from fatal accidents are included in serious-injury totals.

Preserve calendar and fiscal year as separate period metadata. Preserve exposure measures with their own units and source period. Rates should be recalculated only if numerator and denominator have matching entity scope, period, unit and definition; retain published rates alongside any derived rate and label the latter as derived. Company-level production or manpower is not a mine-level denominator.

## 6. Establish source priority without erasing evidence

For each question, identify the authoritative source appropriate to the unit and measure: DGMS for statutory/statistical mine-safety series and event statements; Ministry of Coal for CIL/subsidiary reporting and annual report tables; Parliament for the exact answer/annexure and later public revisions. A source hierarchy is a retrieval and review priority, not an automatic rule that one institution overrides another.

Before declaring a “selected” value, require: (a) exact source table/footnote review, (b) period and population match, (c) definition match, (d) arithmetic/aggregate check where valid, and (e) a recorded reason. Keep source values unchanged and store any selected analytical value in a separate derived view with a link back to all candidate observations.

## 7. Required validation before creating any modeling frame

1. Validate schema, entity-year uniqueness at the intended level, numeric types, allowed nonnegative counts, units and blank semantics.
2. Check source year coverage and whether a value is full-year, partial, provisional, final or revised.
3. Verify extracted values against rendered official tables, not citations alone; maintain reviewer and page-level evidence.
4. Reconcile sums only when the source’s population, period and measure definition align. Keep a mismatch visible if they do not.
5. Review mine identity matches using official operator/state/mine-type/location evidence. Retain original labels; store crosswalk confidence and do not auto-deduplicate same-year records.
6. Establish complete operating mine-year roster and explicit zero logic, plus mine-level exposure and pre-period predictors, before asserting risk probabilities. These are not established by the current accident extracts.
7. Freeze test/evaluation temporal cutoffs and source vintages before modeling; exclude information published after the prediction date from predictors.

## 8. Current source-of-truth status

There is no single reconciled, complete Indian-only source of truth yet. The Q181 extract is the strongest currently documented mine-year source for 2020–2024, with provisional 2024 and incomplete roster semantics. The 1999–2025 company expansion is the broadest company/subsidiary reference but includes source conflicts and inherited values that need verification. The 155-row expanded file and 42-row mixed file are convenience compilations, not authoritative masters. Keep them unchanged and avoid using them as a training table until grain, source vintage, missingness and overlap decisions are resolved.

The pipeline-reference scan found no reference to these Indian datasets in the checked application/model directories. No modeling pipeline was run as part of this audit.
