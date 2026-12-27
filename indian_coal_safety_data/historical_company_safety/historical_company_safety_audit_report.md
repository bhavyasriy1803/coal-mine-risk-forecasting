# Historical company safety data: read-only audit

Audit date: 26 October 2026  
Scope: the existing CSV, source ledger, and validation report in this directory. No existing file was edited.

## Executive findings

- The dataset has **153 rows**, **13 columns**, nine entities, and all 17 years from 2000 through 2016. It is exactly 17 years × 9 entities, with one row for each entity-year and no duplicate keys.
- The 13-column source ledger is **an exact row-for-row copy of the dataset**, not an independent record of sources or revisions.
- All 153 rows have a report, table, page, URL, and reporting-status entry. I checked the four reported measures in each row against its cited primary-source table: **612 of 612 values agree with the cited source vintage**. That confirms transcription against the cited table; it does not establish that each is the final or uniquely authoritative figure.
- **No numeric values are untraceable to the cited table.** There are unresolved cross-vintage comparisons and one subsidiary-to-CIL arithmetic mismatch described below. In addition, 45 page citations are incorrect, and status/revision descriptions need qualification.
- **29 rows are in unresolved source-vintage/reconciliation groups:** all 18 rows for 2010–2011, all 9 rows for 2015, and the 2 directly implicated 2005 NEC/CIL rows. This is a count of rows needing reconciliation, not a claim that every measure in all 29 rows differs. Separately, all 9 rows in 2016 have a documented later fatality revision, with the dataset’s later-vintage value corroborated by subsequent official reports.
- There are 54 blank cells, all in the optional `verification_notes` column for 2000–2005. No year/entity, provenance, or measure cells are blank.

## Structural validation

| Check | Result |
|---|---|
| Dataset rows / columns | 153 / 13 |
| Ledger rows / columns | 153 / 13; exactly identical to dataset across all fields |
| Expected dimensions | 17 years × 9 entities = 153; confirmed |
| Years | Every year 2000–2016 present; 9 rows per year |
| Entities | BCCL, CCL, CIL, ECL, MCL, NCL, NEC, SECL, WCL |
| Entity-year duplicates / missing combinations | 0 duplicates / 0 missing combinations |
| Numeric measures | 4 separate measures; all 612 values parse as non-negative integers |
| Invalid numeric values / negative counts | 0 / 0 |
| Blank cells | 54, only optional `verification_notes` in 2000–2005 |
| Explicit storage types | CSV has no declared types; year and measure values are integer-formatted and parse consistently |

Measures remain separate: `fatal_accidents`, `fatalities`, `serious_accidents`, and `serious_injuries`. Fatal accidents and fatalities are not interchangeable; neither are serious accidents and serious injuries.

## Year-by-year coverage

Each year has nine records: eight subsidiaries plus one CIL aggregate. “Cited-table check” means the four values in every row for that year match the cited table. Where other official vintages disagree, the selected value is not presented here as uniquely definitive.

| Reference year | Rows | Cited report/table in dataset | Audit result |
|---:|---:|---|---|
| 2000 | 9 | DGMS Annual Report 2001, Tables 2.8–2.9 | Cited values checked; notes blank |
| 2001 | 9 | DGMS Annual Report 2002, Tables 2.8–2.9 | Cited values checked |
| 2002 | 9 | DGMS Annual Report 2003, Tables 2.8–2.9 | Cited values checked |
| 2003 | 9 | DGMS Annual Report 2004, Tables 2.8–2.9 | Cited values checked |
| 2004 | 9 | DGMS Annual Report 2005, Tables 2.8–2.9 | Cited values checked |
| 2005 | 9 | DGMS Annual Report 2006, Tables 2.8–2.9 | Cited values checked; serious-accident totals do not reconcile by one |
| 2006 | 9 | DGMS Annual Report 2007, Tables 2.8–2.9 | Cited values checked; report marks figures provisional |
| 2007 | 9 | DGMS Annual Report 2008, Tables 2.8–2.9 | Cited values checked |
| 2008 | 9 | Ministry of Coal Annual Report 2011–12, Table 9.3.2 | Cited values checked; page citation is wrong; table marks 2009–2011 provisional |
| 2009 | 9 | Ministry of Coal Annual Report 2011–12, Table 9.3.2 | Cited values checked; page citation and status are wrong/incomplete |
| 2010 | 9 | Ministry of Coal Annual Report 2011–12, Table 9.3.2 | Cited values checked; page citation/status issue and conflicting official vintages |
| 2011 | 9 | Ministry of Coal Annual Report 2011–12, Table 9.3.2 | Cited values checked; page citation and status are wrong/incomplete; DGMS comparison differs |
| 2012 | 9 | DGMS Annual Report 2012, Tables 2.8–2.9 | Cited values checked; fatality figures are identified as provisional in source |
| 2013 | 9 | Ministry of Coal Annual Report 2013–14, Table 9.8.3 | Cited values checked; page citation is wrong; subject to DGMS reconciliation |
| 2014 | 9 | Ministry of Coal Annual Report 2016–17, Table 4 | Cited values checked |
| 2015 | 9 | Ministry of Coal Annual Report 2017–18, Table 4 | Cited values checked; competing official CIL figures exist |
| 2016 | 9 | Ministry of Coal Annual Report 2017–18, Table 4 | Cited values checked; later official reports revise/corroborate fatalities |

The source/report years above identify the cited publication, not the observation year. The cited series reports calendar years; it should not be read as financial-year observations merely because the source is an annual report.

## Source traceability and verification

Every dataset row has non-empty `source_report`, `source_table`, `source_page`, `source_url`, and `reporting_status`. The cited URLs resolve to official DGMS or Ministry of Coal material. I compared the row values with the corresponding tables in the cited reports wherever the source was available. The selected table values agree with all 153 rows (612 individual measure cells).

Two batches have incorrect printed-page metadata:

- The 36 rows for 2008–2011 cite page 54, but Ministry of Coal Annual Report 2011–12 Table 9.3.2 is on printed page 56 in the official chapter PDF. The table and URL are otherwise the cited source. Official PDF: [Annual Report 2011–12, Safety chapter](https://coal.gov.in/sites/default/files/2019-11/nchap9.pdf).
- The nine 2013 rows cite page 86, but Table 9.8.3 is on printed page 87. Page 86 contains a related CIL table, Table 9.8.1(b), which makes the page error material for subsidiary traceability. Official PDF: [Annual Report 2013–14, Chapter 9](https://www.coal.gov.in/sites/default/files/2019-11/Chap9AnRep1314.pdf).

Thus the table-level value check is positive, while **45 rows do not have an accurate page locator**. The source ledger does not independently resolve this: it duplicates every dataset value and citation exactly and contains no alternate-source rows or revision history.

For a concise issue count: 153/153 rows are traceable to a specific cited official table; 612/612 measure values match those cited tables; 29 rows are in unresolved value-vintage/reconciliation groups; 45 rows have incorrect printed-page locators; and 18 rows (2009 and 2011) understate the source's provisional status. These categories overlap and should not be added together.

## Discrepancy register

| Issue | Evidence from official sources | Audit classification / implication |
|---|---|---|
| 2010 fatal accidents and fatalities | Ministry of Coal AR 2010–11 reports CIL 77/95; the dataset’s cited MoC AR 2011–12 Table 9.3.2 reports 75/93; DGMS AR 2012 reports 75/94. The latter two also differ in serious measures (MoC 187/206; DGMS 189/208). | **Unresolved official-vintage/measure discrepancy**, with provisional/reconciliation context. The dataset matches its selected table, but no single value should be silently substituted. The existing validation report’s comparison does not identify the dataset’s actual 2010 table value correctly. |
| 2011 totals | MoC AR 2011–12 reports CIL 55/56/173/187 and notes 2009, 2010, and 2011 figures as provisional. DGMS AR 2012 reports CIL fatal figures 50/52 and serious figures 234/252. | **Unresolved cross-source discrepancy.** Both are official sources; reference year is calendar year. Preserve source vintages and investigate revision/reconciliation history. Dataset status marks 2011 as `reported`, which fails to carry the MoC table’s provisional note. |
| 2009 status | MoC AR 2011–12 Table 9.3.2 includes a note that 2009–2011 data are provisional. | **Status metadata issue**, not evidence that the transcribed values differ from the cited table. Nine 2009 rows are marked `reported`. |
| 2015 totals and scope | MoC AR 2015–16 calls 37 fatal accidents, 37 fatalities, 134 serious accidents, and 141 serious injuries “Safety performance of CIL in 2015.” MoC AR 2017–18 Table 4 gives the CIL row as 38/38/132/140. A later MoC AR 2019–20 graph shows 38 fatalities and 141 serious injuries for 2015. | **Official-vintage conflict plus scope-label error in the existing validation report.** The 37/37/134/141 figures are CIL, not an all-coal-sector aggregate. Fatality/serious-injury figures also vary by publication vintage. Establish whether values were revised, and retain each vintage until then. |
| 2016 fatalities revision | MoC AR 2016–17 gives CIL 38/56/113/118 (including ECL fatalities 26); MoC AR 2017–18 gives 38/61/113/118 (ECL fatalities 31); AR 2018–19 repeats the later 61 CIL/31 ECL fatality figures. | **Later official revision/corroboration**, rather than an unsupported transcription. The selected AR 2017–18 values agree with later reporting. Dataset’s broad `conflicting_revisions` status is prudent but does not show which measure changed. |
| 2005 serious-accident arithmetic | DGMS AR 2006 CIL serious accidents = 304; subsidiary rows sum to 305. The NEC row contributes 1 serious accident/1 serious injury in that table. Later DGMS annual reports show NEC as 0 serious accidents/1 serious injury for the year, which would reconcile the subsidiary sum to 304. | **Confirmed one-count mismatch between the cited table’s CIL and subsidiary entries; likely later revision, exact history unresolved.** Keep both printed values and flag the reconciliation; do not force arithmetic balance. Two rows (NEC and CIL) are directly implicated. |
| 2013 reconciliation | MoC AR 2013–14 Table 9.8.3 says the CIL figures are subject to reconciliation with DGMS. | **Source-declared provisional/reconciliation limitation.** The dataset uses this table’s values, but should retain its caveat at measure or row level. |
| Serious-injury interpretation | An official Coal Ministry safety committee document states that serious injuries associated with fatal accidents are also considered in computation of serious injuries. | **Measures can overlap conceptually.** Serious injuries should not be treated as an exclusive, disjoint count from fatal-event injuries. The inclusion note is not consistently reproduced in every older table, so its exact application across all 2000–2016 years remains uncertain. |

Primary documents checked include [DGMS Annual Report 2006](https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2006.pdf), [DGMS Annual Report 2012](https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2012636047836501628259-12.pdf), [MoC Annual Report 2010–11](https://coal.gov.in/sites/default/files/2019-11/xchap9.pdf), [MoC Annual Report 2016–17](https://coal.nic.in/sites/default/files/2019-11/chap11AnnualReport1617en.pdf), [MoC Annual Report 2017–18](https://coal.gov.in/sites/default/files/2019-11/chap11AnnualReport1718en.pdf), and [MoC Annual Report 2018–19](https://coal.gov.in/sites/default/files/2019-11/chap11AnnualReport1819en.pdf). The report’s own source list should be consulted alongside these documents for the earlier DGMS annual reports.

## Interpretation and modelling implications

- Fatal accidents, fatalities, serious accidents, and serious injuries are distinct source measures. Do not substitute one for another or calculate one from another.
- Serious-injury counts may include injuries from fatal accidents; they are not guaranteed to be disjoint from fatalities or accident categories.
- These are calendar-year statistics. Annual-report publication years are not the observation years.
- `aggregation_level` distinguishes eight subsidiary rows from CIL aggregate rows. CIL aggregates sum or summarize subsidiary outcomes; including both levels as independent training observations would double-count information. Model subsidiary and aggregate series separately, or use aggregate rows only for validation/reconciliation.
- Empty years/records must not be turned into zero accident counts. The 2000–2005 blanks are notes only, but any absence in future source coverage still means unknown unless explicitly reported as zero.

## Recommendations

1. Preserve the current files and add an explicit source-vintage/revision ledger before any correction. Record each report’s exact table, **printed page**, value, provisional/reconciliation note, and retrieval URL.
2. Correct the 45 page locators and the nine 2009 plus nine 2011 status descriptions only in a reviewed future update. Keep the existing original values and cite their selected source vintage.
3. Reconcile 2010–2011 and 2015 through additional official report vintages or DGMS/MoC reconciliation notes. Treat 2016 as a documented revision with measure-specific changes. Retain the 2005 subsidiary/CIL mismatch as a flagged source discrepancy unless an official correction is found.
4. Replace the duplicated source ledger with a genuinely separate ledger of source-level observations and alternate vintages; it should not simply repeat the dataset rows.
5. For modelling, start with subsidiary-level records only. Keep CIL aggregates in a separate validation table. Use year-based temporal splits and perform sensitivity checks that exclude provisional or disputed years. Do not describe this series as fully revision-resolved.

## Verified versus unresolved

**Verified:** row/entity/year structure; numeric validity; complete 2000–2016 coverage in the file; 153/153 row values match their cited table vintage; the 2005 mismatch is present in the cited source; the page locator errors and the listed official-vintage comparisons.

**Unresolved:** which official vintage should be treated as canonical for 2010–2011 and 2015; the complete revision history and 2005 NEC correction path; whether the serious-injury inclusion convention applies identically in every older year; and the definitive reconciliation status for tables explicitly marked provisional or subject to DGMS reconciliation.

No existing dataset, source ledger, validation report, backup, or application file was intentionally changed for this audit. The hash comparison performed after writing this new report is the final check of pre-existing file integrity.
