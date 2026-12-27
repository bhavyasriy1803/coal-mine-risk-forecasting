# Lok Sabha Question 181 mine-level full extraction report

## Source and files

- Official source URL: https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals
- Retrieval date: 2026-10-26 (Asia/Kolkata)
- Raw PDF: raw/lok_sabha_q181_coal_mine_accidents_20261026.pdf
- Original PDF size: 593,610 bytes
- Original PDF SHA-256: 8614135f4a600d608bcd07d136ac70366920f9b193bf029f5b39c2835377e9d9
- Extracted CSV: lok_sabha_q181_mine_accidents_2020_2024.csv
- Extracted CSV SHA-256: a202b7765c9de211a238b52ff92bf398f2b637cfa04ebab9e805936740fbdc6c
- The existing 155-row dataset, its backup, the raw PDF, and the earlier 13-row test CSV/report were not overwritten or edited.

## Extraction method and staged visual checks

The source PDF was downloaded as received and not re-encoded. The mine table occupies printed pages 4-17. Each page was processed as a separate batch with pdfplumber 0.11.9 table extraction, preserving the table sequence; merged state and year headings were carried forward only until the next printed heading. Rows were then checked against rendered page images, including state/year continuations, all five measure cells, row ordering, and the page 17 grand-total and 2024-provisional footnote. Wrapped line breaks within state and mine-name cells were joined with a single space; spelling, case, and punctuation were otherwise retained. No OCR correction or inferred zero was applied.

- Pages checked: 4-17, all 14 annexure table pages.
- Records checked against rendered PDF: 502/502; five numeric cells per record (2,510 measure cells) checked.
- Records by page: p4: 36, p5: 40, p6: 36, p7: 36, p8: 41, p9: 38, p10: 38, p11: 36, p12: 36, p13: 35, p14: 37, p15: 39, p16: 40, p17: 14.
- Unparsed or context-ambiguous table rows: 0.
- Aggregate grand-total row on page 17 was excluded from the mine CSV and used only for validation.

## CSV validation

- Data rows: 502; columns: 13.
- Columns: state, year, mine_name, fatal_accidents, fatalities, serious_injuries_fatal_accidents, serious_accidents, serious_injuries_serious_accidents, source_pdf_page, source_table_row, data_status, source_footnote, review_note.
- Years: 2020 (103), 2021 (121), 2022 (114), 2023 (86), 2024 (78).
- States as printed: Chhattishgarh (55), Gujarat (4), Jharkhand (82), Madhya Pradesh (55), Maharashtra (34), Orissa (23), Rajasthan (2), Tamil Nadu (6), Telangana (181), Uttar Pradesh (7), West Bengal (53).
- Missing values in state, year, mine name, five measures, source page/row, and data status: 0.
- The source_footnote field is populated on all 78 rows for 2024 and blank on the 424 earlier-year rows because no such footnote applies to those rows.
- Exact/case-insensitive candidate key duplicates (state, year, mine_name): 0.
- Potential mine-name review flags: 10 rows in 5 groups. Source names are kept verbatim and no suspected aliases were merged:
  - Chhattishgarh 2021: KUMDA 7&8 INCLIE (possible source typo/truncation).
  - Chhattishgarh 2023/2024: JHILIMILI / Jhilimili UG Mine.
  - Jharkhand 2022/2023: AMALGAMATED MURAIDIH PHULARITAND COLLIER / AMALGAMATED MURAIDIH PHULARITAND COLL.
  - Madhya Pradesh 2021/2022/2024: JAMUNA 1&2 MINE / JAMUNA 1 & 2 UG MINE.
  - Telangana 2022: KALYANAI KHANI OCP MINE / KALYANI KHANI OCP; both rows have identical measures and remain separate pending identity review.
- State spelling in the source, including Chhattishgarh and Orissa, is retained.

## Reconciliation

Annual coal totals published on printed page 2 compare with sums of the extracted mine rows:

| Year | Fatal accidents: extracted / published | Serious accidents: extracted / published |
|---:|---:|---:|
| 2020 | 48 / 48 | 117 / 117 |
| 2021 | 43 / 43 | 186 / 186 |
| 2022 | 24 / 24 | 181 / 181 |
| 2023 | 38 / 38 | 117 / 117 |
| 2024* | 42 / 42 | 115 / 115 |

All annual comparisons match. The source grand totals on printed page 17 also match the sum of mine-level records for all five measures:

| Measure | Extracted sum | Published grand total |
|---|---:|---:|
| Fatal accidents | 195 | 195 |
| Fatalities | 226 | 226 |
| Serious injuries associated with fatal accidents | 32 | 32 |
| Serious accidents | 716 | 716 |
| Serious injuries associated with serious accidents | 738 | 738 |

The PDF does not publish state-level subtotal values, so state-level reconciliation is unavailable.

## Limitations

The document describes state-wise and coal-mine-wise accident details but does not establish whether every operating mine is listed or how mines without reportable accidents are treated. All 502 listed rows contain at least one fatal or serious accident, but missing mine rows remain unknown and must not be treated as zero. The state/year totals reconcile exactly; the five name-review groups remain unresolved and should be reviewed before entity-level longitudinal analysis. 2024 is provisional as stated in the source.
