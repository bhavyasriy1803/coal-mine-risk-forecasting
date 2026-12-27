# Lok Sabha mine-level extraction test

- Retrieved: 2026-10-26 (Asia/Kolkata)
- Source URL: https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals
- Source copy: ../raw/lok_sabha_q181_coal_mine_accidents_20261026.pdf
- Source file size: 593,610 bytes
- SHA-256: 8614135f4a600d608bcd07d136ac70366920f9b193bf029f5b39c2835377e9d9
- Extraction method: downloaded the PDF unchanged with curl -fL; inspected PDF metadata with pdfinfo; extracted text/table structure using pdfplumber 0.11.9 extract_tables(); manually transcribed the 13 selected records from rendered source pages using Poppler pdftoppm and visually checked mine name, state section, year heading, each of the five measure cells, and 2024 provisional footnote. Rendered pages were temporary files outside the project.
- Sample file: lok_sabha_q181_sample_20261026.csv

## Sample validation

- Rows: 13 data rows; 10 columns.
- Columns: state, year, mine_name, fatal_accidents, fatalities, serious_injuries_fatal_accidents, serious_accidents, serious_injuries_serious_accidents, source_pdf_page, data_status.
- Coverage: six state labels as printed in the source; years 2020, 2021, 2022, and provisional 2024.
- Manual comparison: 13/13 records agree with the rendered PDF table; 13/13 mine names, state/year headings, and all 65 measure values matched. Extraction accuracy on this sample: 100% (65/65 numeric cells and all row identifiers matched).
- Missing values: 0 across the sample.
- Duplicate candidate keys (state, year, mine_name): 0 duplicates among 13 rows.
- Ambiguous sampled entries: none. The source spelling Chhattishgarh and Orissa, mine-name capitalization, and punctuation are retained as printed.
- The 2024 row is labeled provisional_2024 because the source footnote states 2024 data are provisional.
- No zeroes were inferred for mines absent from the sample or source.

## Totals and reconciliation scope

The answer table on printed page 2 publishes coal-mine annual totals for fatal accidents and serious accidents:

| Year | Fatal accidents | Serious accidents |
|---:|---:|---:|
| 2020 | 48 | 117 |
| 2021 | 43 | 186 |
| 2022 | 24 | 181 |
| 2023 | 38 | 117 |
| 2024* | 42 | 115 |

The annexure grand-total row on printed page 17 reports, across the five listed years, 195 fatal accidents, 226 fatalities, 32 serious injuries associated with fatal accidents, 716 serious accidents, and 738 serious injuries associated with serious accidents. The fatal-accident and serious-accident grand totals equal the sums of the annual totals above. No state-level subtotal table is published; the annexure groups rows under state headings. This 13-row sample is only a subset and cannot reconcile to national or state totals. No full-data reconciliation is claimed.

## Completeness limitation

The annexure describes state-wise and coal-mine-wise accident details for 2020–2024. Every sampled row has at least one fatal or serious accident. The document does not say that every operating mine is listed or explain treatment of mines with no reportable accident. Whether it is a complete mine roster or only mines with reported accidents remains unresolved. Missing mine rows must not be interpreted as zero.

## Extraction assessment

The PDF is text-based and pdfplumber found table structures with the expected five measure columns. The page images confirm this sample can be extracted accurately with manual page-by-page checks. Merged state/year headings continue across page breaks, so automated extraction without context propagation and full validation is not established by this test. The method is suitable to continue with a controlled, manually audited extraction; it is not yet validated for unattended bulk extraction.
