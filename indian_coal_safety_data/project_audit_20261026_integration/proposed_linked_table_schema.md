# Proposed linked-table architecture (Indian coal-safety data)

## Principle

Keep source files immutable and represent each published observation once per source vintage. Do not flatten mine, subsidiary, CIL, national and event-level evidence into one training CSV. Connect analytical views to source evidence through stable IDs and explicit aggregation level, period and missingness semantics.

## Core tables

| Table | One row represents | Key fields |
|---|---|---|
| `source_document` | One official publication/vintage | `source_id` (PK), issuer, exact title, publication date, reporting period, official URL, local path, SHA-256, source format, extraction method, reviewer, verification date, source status |
| `source_observation` | One source-published measure bundle for a named entity and period, preserving exactly what the source printed | `observation_id` (PK), `source_id` (FK), source row/page/table/annexure, printed entity label, source entity level, geographic scope, period start/end/type, status, four/five separate count measures, units, footnote, source completeness statement, raw transcription |
| `entity` | One documented organization or mine identity | `entity_id` (PK), entity type, parent ID, operator, state/district if known, mine type, valid-from/to when documented, identity confidence and evidence |
| `entity_name_alias` | One source-specific name form | `alias_id`, `entity_id` nullable until confirmed, exact source label, normalized candidate label, source ID, page, match decision, confidence, reviewer, decision date |
| `mine_year_roster` | One mine’s operating/covered status in a year | `entity_id`, year, status (operating/closed/unknown), source ID/page, inclusion rule, completeness claim; outcome-zero semantics explicit |
| `safety_outcome_mine_year` | One mine × year observation in a specifically defined mine-year extract | `entity_id` or unresolved source label, year, state, five Q181 measures as separate columns, explicit observation state, source observation ID |
| `safety_outcome_company_year` | One subsidiary or CIL aggregate × year × source vintage | entity ID, year, level (`subsidiary` or `CIL_aggregate`), four measures, reporting-period type/status, source observation ID; never put CIL into subsidiary rows |
| `safety_outcome_national_year` | One national/state aggregate × year × source vintage | geography, year, level, measures, definitions/status, source observation ID |
| `accident_event` (future, if available) | One identified event narrative/event record | event ID, mine ID nullable, event date, event type, casualties, source observation ID, event identity resolution status; do not treat selected narratives as census |
| `exposure_measure` | One entity × period × measure × source | entity ID, period, measure (production, workforce, man-shifts, operating days), value/unit, calendar/FY basis, status, source observation ID |
| `feature_snapshot` (derived, versioned) | One model row at a forecast origin | target entity/period, forecast origin, feature cut-off, lagged outcome IDs, exposure/feature IDs, target observation ID held separately, source policy version, row inclusion/exclusion reason |

## Keys and joins

- Company outcomes key: `(source_id, reporting_period, entity_id, level, measure_bundle)`; different vintages are intentionally distinct.
- Mine outcomes key is not yet safe as `(year,mine_name)`. Use a source row ID now and an `entity_id` only after documented identity resolution. Preserve state and raw label. The 2022 Kalyan Khani pair must remain two source observations with unresolved event/duplicate status.
- Join a subsidiary to the CIL parent for reconciliation, not to create another training row. Join mine outcomes to company tables only for valid roll-up checks where operator, year, reporting basis and measure definitions match.
- Do not treat missing joins as zero. Use explicit observation states such as `reported_nonzero`, `explicit_zero`, `not_in_source`, `not_reported`, `partial_period`, `unknown_roster`, `conflicting`, and `not_applicable`.

## Source vintage and analytic view

Raw `source_observation` rows are append-only. A separate decision table should identify candidate source rows, chosen analytical vintage (if any), selection reason, reviewer/date, unresolved status and sensitivity alternatives. The analytic view may select one value per target task and year, but it must retain the source observation IDs and should not rewrite raw records.

Training views must be generated separately for one target level only. A company model gets subsidiary rows only; CIL and national aggregates stay in comparison tables. A mine model requires a verified mine-year roster and an explicit non-event rule before a missing mine row can become a zero.
