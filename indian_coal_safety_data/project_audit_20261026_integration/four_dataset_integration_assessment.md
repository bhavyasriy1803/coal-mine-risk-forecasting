# Four-dataset Indian coal-safety integration assessment

**Audit date:** 2026-10-26  
**Purpose:** read-only verification and integration assessment of datasets A–D for the Indian-only MineSight thesis. No training or evaluation was performed.

## Executive findings

The four groups are **not four independent datasets**. They overlap heavily, and several files are alternative compilations or source vintages of the same organization-year statistics. The 1999–2025 company expansion (B) includes the 2000–2016 panel (A) and company/subsidiary records also present in the expanded 2007–2024 file (D). Exact key comparisons found 150/153 A–B entity-year records with identical four measures; the three mismatches are two 2005 serious-accident entries and the 2016 CIL fatality value. D and A share 54 exact company-year labels: 45 records match and 9 differ. D and B share 126 comparable company/CIL year records: 116 match and 10 differ. Those equal rows are repeated observations, not extra sample size.

Dataset C is a different observation level: mine/state/year accident records for 2020–2024. Its annual totals reconcile to the Question 181 source, and its national totals overlap national figures in D for 2020–2022. Those aggregates are validation comparisons, not additional mine observations. C does not establish a complete operating-mine roster or zero-event mines.

**Safe now:** preserve all source-vintage observations; analyze and describe within one aggregation level; perform source reconciliation and build linked provenance tables. A company/subsidiary next-year fatal-accident-count study is **conditionally feasible after verification** of training and test vintages. Mine-level future-risk prediction is **not presently supported** without complete mine-year coverage, stable IDs, explicit non-event observations, aligned exposure and pre-period features. Neither task is ready for model training now.

## Scope and files reviewed

Read the prior Indian-only inventory Markdown/CSV, source-of-truth plan, company-level forecasting design, prediction feasibility assessment, data-quality and update reports, A/B validation/audit reports, B source inventory and expansion validation, source observation/coverage/discrepancy/annual ledgers, C full extraction and mine-name reports, D data/source inventories, and current A–D CSVs and versions. Checked project files for a separately named data dictionary; none was located. Column names and definitions are available in CSV headers and reports, but a consolidated versioned dictionary remains needed. No source was downloaded.

| Group | Canonical file(s) and schema | Period and grain | Actual status / missingness / duplicate checks |
|---|---|---|---|
| **A. Historical company safety** | `indian_coal_safety_data/historical_company_safety/historical_company_safety_2000_2016.csv`, 153 × 13: reference_year, company_or_subsidiary, aggregation_level, 4 counts, source report/table/page/URL, reporting_status, verification_notes. `historical_company_safety_source_ledger.csv` is byte-identical. | Calendar years 2000–2016; 8 subsidiaries + CIL aggregate, 9/year. | 153 expected keys, no duplicates or missing count fields, 54 blank optional notes. Historical audit says all 612 values match their cited source tables. It also finds 29 rows in unresolved vintage/reconciliation groups, 45 wrong page locators, and provisional/status metadata problems. Ledger adds no independent evidence. |
| **B. Expanded company series** | `.../expansion_1999_2025/historical_company_safety_reconciled_1999_2025.csv`, 243 × 12; source observations 252 × 25; source coverage 252 × 24; discrepancy ledger 8 × 10; annual summary 27 × 10. Five `_v2` CSV counterparts and the `_v2` source-inventory Markdown are byte-identical to their canonical files; the `_v2` expansion validation report differs in its checksum and preservation sections. | Labels 1999–2025; CIL + 8 subsidiaries. Intended annual organization-level counts. | 243 unique entity-year rows, 9/year. 1999 has 9 directly inspected rows; 2000–2016 inherited from A (which has prior cited-table verification); 2017–2023 is inherited and explicitly needs page-level recheck; 2024 and 2025 are partial-period rows. Company-level missing measures: fatalities 2, serious accidents 2, serious injuries 1; eight selected_source_id cells blank. Do not treat this as a fully verified balanced panel. |
| **C. Mine-level Q181** | `indian_coal_safety_data/mine_level/lok_sabha_q181_mine_accidents_2020_2024.csv`, 502 × 13; test extract 13 × 10; raw PDF `.../mine_level/raw/lok_sabha_q181_coal_mine_accidents_20261026.pdf`. | Calendar years 2020–2024; state × mine label × year. Five measures kept separately. | Full extraction report documents 502/502 rows and 2,510 measure cells checked against rendered PDF pp.4–17; totals reconcile to printed annual/grand totals. No missing key/measure cells; source footnote blank where not applicable; 10 name-review flags/5 groups. 2024 explicitly provisional. No exact state-year-name duplicate key, but two different 2022 Kalyan Khani labels have identical outcomes and likely same physical mine; unresolved as duplicate records/events. |
| **D. Expanded Indian safety data** | `indian_coal_safety_data/expanded_collection/expanded_indian_safety_data.csv`, 155 × 19; backup snapshot 137 × 19. | Calendar years 2007–2024 (2012 gap); mixed subsidiary, company aggregate and national rows. | 112 subsidiary, 32 company, 11 national rows. Outcome blanks: fatal accidents 1, fatalities 2, serious accidents 1, serious injuries 1; production/workforce blank in all 155. No duplicate `(level,year,entity)` keys. 2020–21 addition of 18 CIL/subsidiary rows cross-checked by update report. Existing 2024 CIL row conflicts with Ministry figures. Backup is a pre-update version; not a second panel. |

**Observation-level separation:** A/B/D company-level rows; C mine-level rows; national D rows are aggregates. CIL aggregate is not an independent subsidiary. Event narratives, where present elsewhere, remain selected events and are not a complete event census.

## Direct overlap comparisons

| Comparison | Matched keys and outcome | Finding | Integration meaning |
|---|---:|---|---|
| A ↔ B reconciled | 153 same `(year,entity)`; 150 equal on all four measures; 3 differ | 2005 NEC serious accidents (A=1; B blank), 2005 CIL serious accidents (A=304; B blank; its subsidiary components sum to 305 in the DGMS vintage), 2016 CIL fatalities (A=61; B reconciled value blank). The source-vintage record documents 56 in MoC AR 2016–17 versus 61 in later MoC reports; B leaves its selected CIL value unresolved rather than storing 56. | B substantially reuses A. Use a single curated value per source-vintage decision, while keeping both original datasets and all candidate observations. Never concatenate A+B. |
| A ↔ D | 54 comparable `(year,entity)` rows; 45 equal; 9 differ | 2009 CIL and SECL serious accidents/injuries; 2010 CIL, BCCL, ECL, MCL, NCL, SECL, WCL differ on some/all measures. D commonly follows the earlier MoC AR 2010–11 vintage; A uses later MoC/DGMS table choices. Exact four-measure pairs are recorded in the discrepancy register. | Same underlying years/entities, competing source vintages/values. Preserve source and reporting status. |
| B ↔ D | 126 comparable company/CIL keys; 116 equal; 10 differ | The 9 A↔D differences recur, plus 2024 CIL (D 17/19/26/32 vs B 22/24/28/34 through November). | The 2020–2021 18 CIL/subsidiary updates are among the matching records. The ten mismatches are the nine 2009–2010 vintage differences plus 2024 CIL; mismatches need source locators and period reconciliation, not averaging or silent replacement. |
| C ↔ D national rows | 2020–22: 3 years | D’s “All Mines India (Coal+Non-Coal)” rows numerically match C’s Q181 coal totals for fatal accidents, fatalities and serious accidents. D serious-injury total equals the arithmetic sum of Q181 fatal-event and serious-event injury fields for each year. DGMS SANKET is coal-focused per the project’s source review; D’s “Coal+Non-Coal” scope label is unsupported. | Same national outcomes at different table representations, not additional observations. Verify identical definitions/period before treating the injury sums as the same measure. |
| C ↔ national parliamentary revisions | 2023–24 | 2023 Q181: 38 fatal accidents/41 fatalities; earlier Rajya Sabha Q678: 37 fatal accidents/117 serious accidents. 2024 Q181: 42/53 fatal accidents/fatalities, 115 serious accidents (provisional); 4 Feb 2026 parliamentary answer: 38/49 for 2024. | Competing source vintages/revision candidates. Preserve both; totals reconcile within Q181, but the later national change is not formally reconciled in reviewed reports. |

All slash-ordered four-count values in this report mean fatal accidents / fatalities / serious accidents / serious injuries. The five Q181 measures differ: fatal-event-associated serious injuries and serious-accident-associated injuries are separate.

## Classification rules applied

- **Verified against cited source:** a prior report documents page/table comparison or rendered visual checks. This confirms transcription to that publication, not uniqueness/finality across other official vintages.
- **Provisionally verified:** values match a source table but that source marks the year provisional or subject to reconciliation (e.g., Q181 2024; MoC 2009–2011 note; 2013 reconciliation note).
- **Conflicting across sources:** two official publications or a file and its cited source provide different values for the same nominal entity/year/measure; both retained.
- **Partial-year:** source table specifies through November or another incomplete period (B 2024–25 entries); not eligible as a full-year outcome.
- **Revised:** later official publication repeats a changed value (notably CIL 2016 fatalities 56→61); a formal corrigendum was not found, so revision history is documented but unresolved.
- **Unverified:** a value is inherited or its cited page/table was not individually checked. B 2017–2023 is explicitly in this category pending page-level verification.

## Mine identity and completeness assessment

C’s exact key `(state,year,mine_name)` has no duplicates, but this does not prove physical mine uniqueness. Ten rows were flagged in five groups: (1) KUMDA 7&8 INCLIE, Chhattishgarh 2021, p.4; (2) JHILIMILI 2023 and Jhilimili UG Mine 2024, Chhattishgarh p.5; (3) AMALGAMATED MURAIDIH PHULARITAND COLLIER 2022, Jharkhand p.6, and COLL. 2023, p.7; (4) JAMUNA 1&2 MINE in Madhya Pradesh 2021–22, p.8, and JAMUNA 1 & 2 UG MINE 2024, p.9; (5) KALYANAI KHANI OCP MINE and KALYANI KHANI OCP, Telangana 2022, p.13.

Official records support likely/strong cross-year mapping for Jhilimili, Muraidih-Phularitand and Jamuna; KUMDA maps to SECL Kumda 7/8, but has no second row in this file. The two Kalyan Khani rows likely refer to the same physical SCCL mine and have identical five measures (0,0,0,1,1), but available sources do not determine whether the source table duplicated a record or listed two events. Retain both raw rows; do not count them as separate mines or deduplicate before event-level resolution.

All 502 C records contain at least one fatal or serious accident; the source report says it does not establish whether all operating mines are listed or how mines without reported accidents are handled. Therefore mine-year completeness, zero-event observations and at-risk denominator are unknown.

## Integration recommendation

Do not create one combined model-training CSV. Keep raw source versions immutable and create linked, level-specific views only after audit. See `proposed_linked_table_schema.md`. For company prediction, use subsidiary-only year rows, choose a source-vintage rule and do not include CIL as a ninth independent unit. Use CIL/national values as comparison aggregates. For mine-level prediction, first obtain a complete operating-mine-year roster, official stable identifiers, explicit zero reporting semantics, mine exposure and pre-period predictors.

## Final status

- **Safe now:** source-aware descriptive comparisons, reconciliation tables, provenance linkage, explicit sensitivity analysis across official vintages.
- **Cannot yet claim:** a fully verified 1999–2023 company panel; final 2024–25 annual outcomes; zero accidents for absent mines; unique mine identity for every C row; independent information in overlapping datasets; robust out-of-time performance.
- **Before training:** verify B 2017–2023 source pages, resolve/document target conflicts, select a versioned target table and feature publication cutoff, and preserve time-based test years. For mine prediction also establish roster, mine IDs, zero-event labeling, exposure and features.
- **Are both tasks feasible now?** No. Company/subsidiary forecasting is conditionally feasible after verification; mine-level future-risk prediction is unsupported by the current evidence.
