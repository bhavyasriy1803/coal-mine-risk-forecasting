# Historical company safety expansion validation report (1999–2025)

## Deliverables and scope

This new directory contains a source-coverage matrix, source inventory, source observations, a cautious proposed reconciliation, a discrepancy ledger, annual coverage summary, and this validation report. The outputs preserve source vintages and aggregation level. They are not a balanced panel.

The source-observations file has **252 rows**. It includes 9 directly transcribed 1999 rows, 153 inherited 2000–2016 rows, inherited 2017–2024 CIL/subsidiary rows, 9 direct 2024 table rows, and 9 direct 2025 partial-period rows. The inherited subsets are marked as inherited rather than represented as newly reverified.

## Coverage

- Directly verified 1999 company/subsidiary observations: DGMS AR 2006 Table 2.8 and 2.9, 9 entities (CIL plus eight subsidiaries), each with four count measures.
- The source files provide existing company/subsidiary observations through 2024, but provenance strength varies. 2000–2016 coverage is inherited from the existing 153-row panel; 2017–2024 rows are inherited from the 155-row mixed-level expanded data file, filtered to CIL and its subsidiaries.
- Directly checked current-vintage company tables add 2024 and 2025 up-to-November values. These do not establish full-year 2024/25 totals.
- Year 2012 is present in the inherited 2000–2016 panel. National coal-only figures are not constructed here. No record in the annual summary means source coverage not established, not zero accidents.

## Validation checks

- Source-observation keys checked as `(source_id, reporting_year, entity_name)`: duplicate keys **0**. Distinct source IDs intentionally retain distinct inherited/direct observations and vintages.
- Negative count values: **0**; non-integer count values: **0**.
- Measures are stored in four separate count columns. Rates, production and workforce are blank unless explicitly supported; none were copied into count fields.
- CIL aggregate and subsidiaries are separate entities with explicit `entity_level`; never sum both as independent observations.
- DGMS 1999 CIL totals: fatal accidents/deaths 93/102, serious accidents/injuries 467/502. The subsidiary sums reconcile these four totals in the cited DGMS tables.
- MoC 2024 Table 3 subsidiary sums reconcile to CIL 22/24/28/34. Existing extracted project CIL row instead shows 17/19/26/32; this is registered as unresolved source extraction conflict.
- MoC 2025 up-to-November subsidiary sums are fatal accidents 25, fatalities 34, serious accidents 26, serious injuries 34; published CIL aggregate is 25/32/26/29. Fatalities and serious injuries do not reconcile. Values are preserved and conflict remains unresolved.
- No claim of complete cross-source reconciliation is made for inherited years. See ledger for known 2005, 2010, 2011, 2015 and 2016 conflicts.

## Known discrepancies / interpretation

1. 2005 serious-accident discrepancy: DGMS 2006 reports CIL 304; subsidiary sum 305; NEC's row differs from later Ministry vintage.
2. 2010: MoC AR 2010-11, MoC AR 2011-12 and DGMS AR 2012 disagree on CIL accident counts and persons injured; their source vintages remain separate.
3. 2011: MoC AR 2011-12 versus DGMS AR 2012 show substantial differences. MoC identifies 2009–2011 as provisional in the prior audit evidence.
4. 2015: MoC AR 2015-16 reports CIL 37/37/134/141; later MoC AR 2017-18 reports 38/38/132/140. No explicit correction notice was established.
5. 2016 CIL fatalities: earlier MoC reports 56; later reports 61. Later-vintage change is documented, but explicit revision notice not located.
6. 2024 extraction discrepancy and 2025 CIL-versus-subsidiary arithmetic discrepancy described above.

The legacy report's page-locator errors for 2008–2011 and 2013 are not repaired here; they are an existing provenance defect to resolve when page-by-page PDF verification is done. Exact 2024 values used in the inherited project CSV must likewise be audited against the printed table.

## Suitability

- **Descriptive analysis:** possible only as source-vintage-stratified summaries after filtering to one aggregation level and excluding/annotating unresolved measures.
- **Predictive modelling:** not yet suitable as a finalized continuous panel. Direct page-level re-verification is outstanding for most inherited observations, 2000–2016 source conflicts remain, 2017–2023 rows rely on prior extraction artifacts, and recent years include partial periods. A model should not combine CIL with subsidiary rows.
- These company-level annual outcomes cannot be treated as mine-level risk labels.

## Checksums of new CSV outputs

- `annual_coverage_summary_1999_2025_v2.csv` SHA-256: `63b146f4d40e037f41c3fa667b1b86b749d5b8d3d79b14dde751060ff965db83` (rows: 27)
- `historical_company_safety_reconciled_1999_2025.csv` SHA-256: `d0230511bb50f24d93f4cedc90a45d402936b049ab383227943612a388c16c1e` (rows: 243)
- `historical_company_safety_reconciled_1999_2025_v2.csv` SHA-256: `d0230511bb50f24d93f4cedc90a45d402936b049ab383227943612a388c16c1e` (rows: 243)
- `historical_company_safety_source_observations.csv` SHA-256: `8e9aee7e1fb9244db8653932f426fb1a0ea086a043b8a71ee9cfe337def923db` (rows: 252)
- `historical_company_safety_source_observations_v2.csv` SHA-256: `8e9aee7e1fb9244db8653932f426fb1a0ea086a043b8a71ee9cfe337def923db` (rows: 252)
- `source_coverage_matrix_1999_2025.csv` SHA-256: `5ade50e04ceeee1a57f3047e14b5347e87dd53e8b3374a14d0f2b7894b20acd4` (rows: 252)
- `source_coverage_matrix_1999_2025_v2.csv` SHA-256: `5ade50e04ceeee1a57f3047e14b5347e87dd53e8b3374a14d0f2b7894b20acd4` (rows: 252)
- `source_discrepancy_and_revision_ledger.csv` SHA-256: `e1d3507836abbc96244f50cf59aaf4ec4468dbf4b2163fa9825fadec5442ed63` (rows: 8)
- `source_discrepancy_and_revision_ledger_v2.csv` SHA-256: `e1d3507836abbc96244f50cf59aaf4ec4468dbf4b2163fa9825fadec5442ed63` (rows: 8)

No source PDF was downloaded or modified in this task. The locally existing PDFs were used where available.

## Existing-file preservation

The pre-task hash manifest was saved outside the project at `/tmp/minesight_before_task.sha256`; it is used to verify that pre-existing files remain unchanged after this task. Only files in this new expansion directory are intended outputs.
