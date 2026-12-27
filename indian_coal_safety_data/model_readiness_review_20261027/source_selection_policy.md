# Source-selection policy for Indian coal safety observations

**Prepared:** 2026-10-27  
**Purpose:** establish controlled source-selection rules before creating or modifying a modelling dataset.  
**Scope:** Indian coal safety records documented in the existing DGMS, Ministry of Coal (MoC), and parliamentary source-verification work. This policy does not adjudicate any unresolved value or create a modelling dataset.

## Evidence reviewed

This policy is based on the existing project evidence, especially:

- `indian_coal_safety_data/subsidiary_source_verification_2020_2023_20261027/subsidiary_2020_2023_source_verification_report.md` and `candidate_2022_lineage_trace_report.md`.
- `indian_coal_safety_data/subsidiary_source_verification_2017_2019_20261027/subsidiary_2017_2019_source_verification_report.md`.
- `indian_coal_safety_data/subsidiary_source_verification_2013_2016_20261027/subsidiary_2013_2016_source_verification_report.md`.
- `indian_coal_safety_data/subsidiary_source_verification_2005_2008_20261026/dgms_ar2012_subsidiary_source_check_2005_2008_report.md`.
- `indian_coal_safety_data/subsidiary_source_verification_2005_2006_dgms_vintage_20261027/dgms_ar2006_source_vintage_supplement_2005_2006.md` and `indian_coal_safety_data/subsidiary_source_verification_1999_2004_20261027/dgms_ar2006_source_verification_report_1999_2004.md`.
- `indian_coal_safety_data/historical_company_safety/historical_company_safety_audit_report.md` and `indian_coal_safety_data/project_audit_20261026/targeted_data_discrepancy_register.csv`.

The audits report visually checked source pages and cell-level comparison ledgers. Their counts are comparisons among publication cells and inherited candidates, not counts of independent events or proof that one publication is definitive. This policy does not independently re-open source PDFs.

## Policy decisions

### 1. Ministry of Coal and DGMS conflicts

- There is **no blanket precedence** for MoC over DGMS or DGMS over MoC. Keep each exact printed value as a separate source-vintage observation.
- Select a value as the outcome for a specific analysis only when the sources are demonstrably comparable in entity scope, measure definition, reference period and coverage, and either agree or an official correction/reconciliation explicitly identifies the controlling value. A later publication alone, arithmetic plausibility, or a candidate match is not an adjudication.
- If values disagree without such evidence, mark the affected measure-year as `unresolved_conflict`; exclude it from a single-valued forecasting target. Preserve it for source-vintage sensitivity or descriptive comparison with the disagreement disclosed.
- A published aggregate matching its subsidiary sum is an internal arithmetic check only. It does not prove the correctness of either source or resolve a conflict with another edition.

### 2. Complete versus partial reporting periods

- The annual target is a **complete calendar-year** observation. Require an explicit calendar-year reference and evidence that coverage ends on 31 December (or an unambiguous full-year statement).
- Mark “up to November”, “through November”, “through 31 December”, “through 31.12”, and other cutoffs as period metadata. A November cutoff is `partial_year`, never a full-year target. Do not annualize, prorate, extrapolate, or compare it as if it were a complete year.
- If one table repeats partial-year values under an unqualified year heading, keep the period status uncertain/partial when earlier source evidence indicates that cutoff; do not infer completeness from the heading alone.
- Do not mix financial-year and calendar-year observations. If the period cannot be established, mark `period_unverified` and exclude it from annual outcome training.

### 3. Provisional and revised values

- Preserve every publication edition and its stated status (`provisional`, `final`, `revised`, `subject_to_reconciliation`, or `not_stated`). Do not overwrite an earlier vintage.
- “Subject to DGMS reconciliation” is a qualification, not proof that a later table is a completed reconciliation. “Not stated” is not equivalent to final.
- Use a revised value as the selected value only where an official correction, explicit revision notice, or documented reconciliation connects the two versions. Otherwise label the difference an unresolved source-vintage conflict, even where later editions repeat one of the values.
- A source explicitly marked provisional is eligible for descriptive reporting as provisional, but not as an unqualified verified outcome. Forecast-target use requires an explicitly documented decision and sensitivity analysis; unresolved candidate-year outcomes remain excluded from the primary scored evaluation.

### 4. Missing, blank, dash, unreported and unlisted values

Retain the source token and code its meaning separately. At minimum distinguish: numeric value (including an explicit numeric zero), printed dash, blank cell, measure not reported in that table, entity not listed, not applicable, and unknown/unavailable. Consult the table legend/footnotes where available. Never coerce any absence token to zero. A missing mine, subsidiary or measure is not evidence of zero accidents. Forecast outcome rows require an explicit source-supported numeric value for the complete period.

### 5. Confirmed extraction and lineage errors

- Do not train from a confirmed mis-mapped, shifted, or otherwise erroneous value. Mark it `confirmed_extraction_error` and preserve its original raw value and provenance for audit.
- The 2022 lineage trace confirms that inherited 2022 measure fields contain the 2019–2022 **fatal-accident year sequence** assigned across the four measure columns. The source table itself was checked; the 2022 candidate values are invalid as 2022 outcomes. Six coincidental cell matches do not validate the row.
- Do not repair original candidate files under this policy. A future, separately versioned derived table may contain corrected mappings only after direct source re-extraction and cell-level review, with a transformation log and links to the untouched source observation. The 2022 source table is itself marked through November and cannot serve as a complete-year target.
- Apply the same lineage and column-alignment checks to other years before modeling; the 2022 error demonstrates that citation presence alone is insufficient.

### 6. CIL aggregate and subsidiary rows

- A subsidiary-level training table may contain one row per subsidiary-year only. Keep CIL aggregate rows in a separate aggregate/control table.
- Never append a CIL aggregate as a ninth independent company, pool it with subsidiaries, or count it as an extra observation. CIL overlaps the subsidiary population.
- Reconcile sums only within the same publication, period, scope and measure. Record mismatches (for example 2005 serious accidents and 2024 fatal accidents) without forcing the component sum to equal the aggregate. Where an entity is omitted, a sum of listed companies is incomplete unless the source explicitly establishes full coverage.

### 7. Measures remain distinct

Keep `fatal_accidents`, `fatalities`, `serious_accidents`, and `serious_injuries` in separate fields with source-specific definitions and units. Accident counts are not person counts; never substitute, infer, or derive one from another. Serious injuries may include injuries associated with fatal accidents (explicitly stated in some DGMS material); they should not be assumed mutually exclusive from fatal-event injuries. If headings are duplicated or definitions change, preserve the literal heading and flag the normalized mapping for review. No target may be constructed by combining measures unless a separate, justified target definition is approved.

### 8. Minimum source traceability and verification labels

Each source observation must retain: issuing organization; exact report title/edition and publication date if stated; accident/reference year; exact reporting-period start/end and calendar/financial-year basis; entity name as printed and documented entity level; measure name as printed and normalized measure; literal value/token and units; table/statement/annexure; printed page and PDF page (or state that a printed number is unavailable); official URL and local source path; source-file checksum/retrieval metadata when available; provisional/final/revision notes; extraction method; visual-page check status; candidate lineage/transformation; and a verification classification.

Use separate, explicit statuses such as `directly_verified_source_cell`, `provisional_source_cell`, `partial_year`, `revised_vintage`, `unresolved_conflict`, `not_reported`, `not_listed`, `confirmed_extraction_error`, and `inherited_unverified`. A match with an inherited CSV is not itself source verification. Do not collapse status into a single vague “verified” flag.

### 9. Forecast inclusion and exclusion rules

For a subsidiary-year next-year accident forecast, include an outcome only if all apply:

1. It is an Indian coal observation at the intended subsidiary level, with stable/documented entity identity and no aggregate duplication.
2. The target measure is directly traceable to a source table and its literal value, scope and definition are clear.
3. The target is a complete, calendar-year, numeric observation—not partial, blank, unlisted, unreported, or unresolved across sources.
4. No known extraction/lineage error affects the target. Any derivation is versioned and auditable.
5. The outcome and predictors align to the stated forecast horizon; every predictor was available before the forecast period. No future-year values, revised later information unavailable at prediction time, or target-derived variables may leak into predictors.
6. Entity/year keys are unique at the chosen aggregation level; source-vintage and definition changes are handled transparently.

Exclude CIL aggregates from subsidiary training, partial-year observations from full-year targets, unresolved values from the primary scored evaluation, and absence tokens from numeric outcomes. They may be retained in separate audit/sensitivity tables, never silently discarded from provenance. National, CIL, subsidiary and mine-level records must not be pooled into one training frame.

### 10. Evidence required before safety-risk prediction

Before attempting a predictive claim, the project must have: (a) a frozen, versioned source-of-truth/derived-observation table following this policy; (b) direct, measure-specific checks for all included target values, including resolution or documented exclusion of source conflicts and the 2022 lineage error; (c) complete-year target coverage for the chosen training and temporal test periods; (d) source-supported predictor values known at prediction time, with reliable exposure such as workforce/person-hours/production if rates or exposure-adjusted risk are claimed; (e) stable entity definitions and explicit treatment of subsidiary reorganizations; (f) enough independent entities and usable historical years after exclusions to support the proposed chronological evaluation; and (g) a predeclared target, horizon, temporal split, baseline and sensitivity plan. For mine-level prediction, additionally require stable mine IDs, a complete operating mine-year roster, explicit zero-event mine-years, reliable exposure and pre-period predictors. Accident-listed-only tables do not satisfy those conditions.

The existing audits identify unresolved source versions across multiple years, provisional or partial-year values, an invalid inherited 2022 row, and missing mine-roster/zero-event evidence. Therefore this policy does **not** authorize creation of a modelling dataset or support an unqualified prediction claim.

## Next controlled step

Build a record-level decision ledger from the existing comparison CSVs: map each candidate entity-year-measure to its source vintages, period/status, and decision under this policy. Then manually inspect and resolve only cases where an official correction/reconciliation or a source locator/extraction mistake may supply evidence; otherwise retain and exclude unresolved cells as stated. Do not edit inherited datasets. Reassess whether enough complete, non-conflicting observations remain before constructing a separate, versioned modelling table.

---

## Amendment A1 — DGMS statutory precedence (2026-10-28)

**Approved by:** project owner, in chat, 2026-10-28.
**Pre-amendment file SHA-256:** `75919a830b6813edd69f5e5a8aca3aec41dd752e2ed5c4cfb082229c063d7a5f`. All sections above are unchanged; this amendment adds one rule and overrides §1 and §3 only where it applies.
**Evidence:** `indian_coal_safety_data/dgms_statistics_of_mines_vol1_20261028/SOM_VOL1_2010_2015_REPORT.md`.

### Rule

For a CIL-subsidiary, complete-calendar-year outcome, a value printed in DGMS *Statistics of Mines in India, Volume I (Coal)* for that reference year (hereafter SOM) is the **controlling value**. It prevails over:

1. DGMS publications that mark the value provisional (e.g. Standard Notes; Annual Reports whose table notes flag the year provisional);
2. Ministry of Coal tables, whatever their stated status.

### Conditions (all required)

- The entity is listed in the SOM statement. Not listed means no SOM value; the earlier §1–§9 decision stands unchanged.
- The SOM row satisfies the statement's printed internal totals, or any inconsistency is documented and does not affect the selected measure.
- The value is traceable to an archived SOM PDF with checksum, statement and PDF page.
- No DGMS publication that is **not** marked provisional prints a different value. If one does, the key remains `unresolved_conflict`.
- No confirmed extraction or lineage error affects the SOM cell.

### Scope and limits

- Applies to fatal accidents, fatalities (persons killed), serious accidents and serious injuries (persons seriously injured), each kept as a separate measure (§7).
- Applies only to years for which a SOM edition is held: currently 2010–2015. It does not admit any other year, partial-year value or CIL aggregate.
- The superseded editions remain in the ledger as source vintages; nothing is deleted or overwritten.
- The rule does **not** establish when SOM values became available. Point-in-time availability for forecasting (§9 item 5) remains unverified, so these outcomes support retrospective hindcasting unless publication dates are established.
- Options considered and **not** adopted: admitting values where two or more provisional DGMS editions agree without a SOM value; DGMS precedence for years without SOM.

### Basis

- SOM is compiled from statutory annual returns under the Coal Mines Regulations, 1957, plus DGMS enquiry into every fatal accident (SOM introduction).
- None of the six editions held (2010–2015) marks any statement as provisional.
- Across the 184 subsidiary-year-measure keys compared, SOM never disagrees with a DGMS edition that is not marked provisional.
- Ministry of Coal safety tables carry the qualification "subject to DGMS reconciliation", naming DGMS as the reconciling authority.

### Ledger correction noted

The row-level ledger normalises the 2015 SOM `source_status` to `provisional`, although its raw status is `not_marked_provisional_in_statement`. This amendment treats SOM according to the printed source. The inherited ledger file is left unchanged.

---

## Amendment A2 — SANKET statutory precedence, 2016–2022 (2026-10-28)

**Approved by:** project owner, in chat, 2026-10-28 ("Approve as recommended").
**Pre-amendment file SHA-256:** `48f3683a6963d91d3d675a4f69a1fd11b62fbbf19f7c85795405f99e807af99f`. Earlier sections, including A1, are unchanged.
**Evidence:** `indian_coal_safety_data/sanket_2016_2022_extraction_20261028/SANKET_2016_2022_REPORT.md`.

### Rule

Amendment A1's rule and conditions apply to DGMS *SANKET: Statistical Analysis & Numbers — Key Evaluation of Trends in Coal Mine Accidents 2016–2022* (2024), Statements 3.2–9.2, for reference years 2016–2022. Where a CIL subsidiary is listed in the year's company statement, its printed value is the controlling value over DGMS editions marked provisional (DGMS Standard Note 2019 for 2016–2018) and over Ministry of Coal tables.

### Owner decisions recorded with this amendment

1. **WCL 2016 fatal accidents:**
   - v1/v2 hold **5**, from Ministry of Coal editions and the provisional DGMS Standard Note 2019.
   - SANKET Statement 3.2 prints **6**, corroborated by its cause-wise Statement 3.5.
   - Target v3 uses **6** and records the superseded value and reason. v1 and v2 files are not modified.
2. **NEC 2016–2022:** NEC is absent from the company statements, so A2 admits no NEC value. The explicit zeros in the cause-wise Statements X.5/X.6 are **not** used as outcomes. NEC rows already eligible under the v1 rules are unaffected.

### Basis

- Statement X.2 has the same title and 14-column layout as *Statistics of Mines Vol. I* Statement 5.7a.
- 392/392 internal and cross-table checks pass.
- SANKET's 2013–2015 national back-series equals the statutory volumes' all-India totals in 12/12 cells.
- The earlier audit's independent transcription agrees in 140/140 cells.
- No DGMS edition not marked provisional disagrees with SANKET.

### Limits

- Publication (2024) post-dates every reference year, so A2 values support retrospective hindcasting only.
- SANKET has no exposure data.
- A2 admits no year outside 2016–2022.

### A2 addendum — 2016 secondary measures (2026-10-28)

**Approved by:** project owner, in chat, 2026-10-28 ("Use SANKET values").
**Pre-addendum file SHA-256:** `c96962f749bde4aac570e3e059c40683aaaee79058957406b0532f6f66b0ce3a`.

Eleven 2016 values had been eligible only because three Ministry of Coal editions agreed and no DGMS edition existed at the time. In target v3's outcome views they are superseded by SANKET Statement 3.2, so each measure is a single-publisher (DGMS) series:

| Measure | Cells (previous value → SANKET value) |
|---|---|
| Fatalities | BCCL 6→12, CCL 4→6, SECL 9→11, WCL 5→6 |
| Serious injuries | BCCL 5→6, CCL 8→7, ECL 44→20, MCL 7→4, NCL 13→11, SECL 27→24, WCL 14→17 |

**Reason:** across 2016–2021, Ministry of Coal and DGMS figures differ systematically and in opposite directions:
- Ministry fatal measures are never higher than DGMS;
- Ministry serious measures are mostly higher.

The two publishers are therefore treated as different scopes, not as interchangeable editions.

**Record:** previous values are kept in `superseded_value`, and v1/v2 files are unchanged. Fatal accidents are affected only by the separately approved WCL 2016 decision.
