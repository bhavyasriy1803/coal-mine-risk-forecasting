# DGMS *Statistics of Mines in India, Vol. I (Coal)* 2010–2015: acquisition and verification

**Date:** 2026-10-28. Downloads approved by the project owner in chat.
**Scope:** acquisition, extraction and cross-checking only. No policy, target table, model or application was changed.

## 1. Sources acquired

`som_vol1_source_manifest.csv` records the URL, local path, SHA-256, size and page count for each file.

| Year | Local file | Pages | SHA-256 (prefix) | Note |
|---|---|---|---|---|
| 2010 | `sources/DGMS_SOM_Vol1_Coal_2010.pdf` | 188 | 6117056e | from `MERGED_COAL10.pdf` |
| 2011 | `sources/DGMS_SOM_Vol1_Coal_2011.pdf` | 178 | a278ab16 | first transfer truncated; resumed to full 8,929,251 bytes with valid `%%EOF` |
| 2012 | `sources/DGMS_SOM_Vol1_Coal_2012.pdf` | 185 | 7f52b6b6 | text layer uses shifted glyph codes (see §3) |
| 2013 | `sources/DGMS_SOM_Vol1_Coal_2013.pdf` | 174 | 7df93d85 | |
| 2014 | `sources/DGMS_SOM_Vol1_Coal_2014.pdf` | 153 | 289e3c9b | |
| 2015 | existing `subsidiary_source_verification_2013_2016_20261027/sources/DGMS_Statistics_of_Mines_Coal_2015.pdf` | 129 | 5a20685a | already in project; not re-downloaded |

All files come from `https://www.dgms.gov.in/writereaddata/UploadFile/`. Editions after 2015 were not found online.

## 2. What was extracted

`extract_som_vol1.py` writes `som_vol1_source_cells_2010_2015.csv`: **1,891 source cells**, one row per printed cell, with year, entity, statement, field, literal value, representation (`numeric_value` / `dash_printed` / `entity_not_listed`) and PDF page.

| Statement | Content (owner-wise, calendar year) | Years |
|---|---|---|
| 1.3 | Average daily employment: mines, total incl. contract, contract, below-ground / opencast / above-ground, men / women | 2010–2015 |
| 1.5 | Manshifts worked: below-ground / opencast / above-ground / total | 2010–2015 |
| 2.3 | Below-ground mines by degree of gassy seam (I, II, III and combinations) | 2010–2014; **2015 published by state/district only** |
| 5.7a | Fatal and serious accidents; persons killed and seriously injured by place and sex | 2010–2015 |

The 2010–2012 edition titles 5.7a "Number of accidents and placewise casualties…"; 2013–2015 use "Casualty/serious injury rates…". Column layout (14 fields) is identical in all six years.

## 3. Verification

- **Internal arithmetic.** Every extracted row is checked against the table's own printed totals (`som_vol1_arithmetic_checks.csv`): **318 of 319 pass**.
  - The one failure is **2013 SECL manshifts**: printed parts 10,853,098 + 1,841,005 + 4,845,735 = 17,539,838 vs printed total 17,549,344 (difference 9,506).
  - On the rendered page, all four printed numbers match the extraction, and each column sums exactly to the printed CIL column total. The inconsistency is therefore in the source's SECL total cell and carries into the CIL row total. It is recorded, not repaired.
- **Visual checks against rendered pages:** 2012 Statement 5.7a (all 8 × 14 cells match the decoded text) and 2013 Statement 1.5. The 2013 Statement 5.7a was also checked against two independent DGMS editions (§4).
- **2012 glyph decoding.** The 2012 PDF encodes characters as `(cid:n)` with n = code − 29 (e.g. space = 3, "-" = 16, "N" = 49). Decoding is a fixed font-mapping correction, not a value change. It was confirmed against the rendered page.
- **Owner-code collision.** In 2013 a second, non-CIL owner is also printed as "SECL" (1 mine, 390 employees). Only the row in the CIL block is used; the other is logged in `som_vol1_extraction_notes.txt`.
- **Absences preserved.** NEC is absent from 5.7a in 2013 and 2015 (recorded as not listed, not zero). NCL has no below-ground workings (printed "--"); NCL is absent from 2.3.

## 4. Agreement with existing evidence (`som_vs_existing_editions_2010_2015.csv`)

Comparison covers the four outcome measures against every edition in the project's row-level ledger.

| Year | SOM equals every DGMS edition in ledger | Where it differs |
|---|---|---|
| 2010 | 32/32 | — |
| 2011 | 32/32 | — |
| 2012 | 28/32 | BCCL SA 31 vs 24, SI 33 vs 26; NCL SA 7 vs 6, SI 7 vs 6. DGMS AR 2012 explicitly marks 2012 provisional. |
| 2013 | 28/28 | — (NEC not listed) |
| 2014 | 28/32 | 4 fatal-accident cells. SOM equals DGMS AR 2014 in all 8; the differing edition is DGMS Standard Note 2016 (explicitly provisional). |
| 2015 | 14/28 | Differences are with DGMS Standard Note 2016 (provisional). SOM 2015 was already in the ledger. |

SOM agrees with the MoC editions in only 55 of 152 comparable cells.

**Interpretation.**
- The statutory volume never disagrees with a DGMS publication that is not marked provisional.
- Where a provisional DGMS edition differs, the volume either matches the same-year Annual Report (2014) or revises a value the Annual Report flagged as provisional (2012).
- This consistently supports treating SOM as DGMS's controlling compilation.
- It is still not a written DGMS statement of finality, and returns can be "late or absent" per the report's own notes. Under the current `source_selection_policy.md`, therefore, these conflicts **remain unresolved until the project owner approves a precedence rule**. Nothing was promoted to eligible.

## 5. Candidate panel

`ml/som_panel.py` writes `som_vol1_subsidiary_year_candidate_2010_2015.csv`. It has 48 subsidiary-years (8 × 6) of printed values only:
- 46 with accident outcomes;
- 48 with employment and manshifts;
- 35 with gassy-seam counts.

It is a **candidate source view, not a target table**.

Early observations, descriptive only and not modelled:
- Fatal accidents per 10 million manshifts vary several-fold between subsidiaries (e.g. NCL 2010 21.5 vs MCL 2013 1.4).
- NEC's very small exposure (≈0.5–0.7 M manshifts) makes its rates jump between 0 and 31. This is expected Poisson noise and argues for an exposure-offset count model rather than raw counts or raw rates.
- ECL's serious accidents fall from 84–87 (2011–12) to 21 (2015), while fatal accidents stay at 5–13. Serious-accident reporting and fatal outcomes do not move together within subsidiaries over this window.

## 6. Coverage and leakage implications

- **If a DGMS statutory-precedence rule were approved,** 2010–2015 could contribute up to 46 subsidiary-year fatal-accident outcomes (NEC 2013 and 2015 remain unlisted), against 15 eligible today in those years (2010: 4, 2013: 7, 2014: 3, 2015: 1). All 46 would come with same-source exposure and, for 2010–2014, gassy-seam covariates.
- **Publication timing is still unknown** for every edition. Until it is established, these values support **retrospective hindcasting** only. Exposure and structural covariates should be lagged at least one year, and the thesis must state that point-in-time availability is unverified.
- **2016 onward** still has no statutory volume online. Requesting later editions (DGMS publications section, RTI, or library holdings) is the only route to a consistent recent series.

## 7. Files

| File | Content |
|---|---|
| `sources/*.pdf` | Original downloads (unchanged) |
| `extract_som_vol1.py` | Extractor + arithmetic checks |
| `som_vol1_source_manifest.csv` | URL, path, SHA-256, size, pages |
| `som_vol1_source_cells_2010_2015.csv` | 1,891 printed cells with provenance |
| `som_vol1_arithmetic_checks.csv` | 319 identity checks |
| `som_vol1_extraction_notes.txt` | Collisions, unpublished statements, source inconsistency |
| `som_vs_existing_editions_2010_2015.csv` | Cell-level comparison with ledger editions |
| `som_vol1_subsidiary_year_candidate_2010_2015.csv` | Candidate panel (printed values only) |
