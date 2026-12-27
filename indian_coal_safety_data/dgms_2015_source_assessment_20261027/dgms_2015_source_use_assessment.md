# DGMS 2015 source-use assessment

## Finding

The supplied PDF is useful as a primary-source vintage for the 2015 company-level accident counts and as a source of one-year exposure candidates. It should be added to the project’s evidence trail, not substituted for the eligible fatal-accident target or treated as a continuous panel. No existing dataset or audit was changed.

## Accident evidence inspected

DGMS *Statistics of Mines in India, Volume I (Coal), 2015*, Statement 5.7a (printed page 63; PDF page 78), was inspected as extracted text and rendered page image. It reports fatal accidents, serious accidents, persons killed and persons seriously injured by company. The seven listed CIL-subsidiary values are: BCCL 7/12/7/15; CCL 3/9/3/9; ECL 8/21/8/22; MCL 3/4/3/4; NCL 1/12/1/13; SECL 10/33/10/36; WCL 7/17/7/20, in the order fatal accidents / serious accidents / fatalities / serious injuries. NEC is not listed in Statement 5.7a, so no numeric value is assigned to NEC from this table.

The CIL aggregate in the same table is 39 fatal accidents, 108 serious accidents, 39 fatalities and 119 serious injuries. The seven listed subsidiaries sum to those published CIL totals. This is an aggregate check, not proof that NEC had zero events, and CIL is not an additional subsidiary observation. The national row reports 54 fatal accidents, 302 serious accidents, 55 fatalities and 316 serious injuries. Fatal accidents and fatalities remain distinct measures.

The existing 2015 comparison ledger shows source-vintage disagreement: the Ministry of Coal 2017–18 subsidiary values differ from DGMS 2015 for CCL (2 vs 3), ECL (7 vs 8) and WCL (8 vs 7); the other listed subsidiaries match. The DGMS 2015 CIL total is 39, while Ministry publications in the existing comparison report CIL totals of 37 (2015–16) and 38 (2017–18). An earlier DGMS Standard Note reported provisional 2015 values through 31 December that differ from the DGMS statistical report. The inspected DGMS 2015 table makes its values legible but does not reconcile these publication vintages. Preserve them as conflicts; do not select a winner from this evidence alone.

The eligible target table currently contains a 2015 NEC value of 0 based on Ministry evidence. Statement 5.7a cannot independently verify that zero because NEC is absent. Other DGMS tables show dash marks for NEC; those marks are not converted to zero in the new ledger.

## Exposure evidence

Statement 1.3 (printed page 5; PDF page 16) reports average daily employment, including contract employment, for all eight subsidiaries. Statement 1.5 (printed page 8; PDF page 19) reports total man-shifts for all eight. The separate exposure CSV records these 16 subsidiary-year values and the corresponding CIL aggregate controls. Each sums to its CIL control in the report. These are potential exposure denominators or predictors, not yet cleared modelling features: the report describes annual returns that can be late or absent, and this is only one year. Statement 5.7b also contains company accident/injury rates, but its single-year rates do not create a longitudinal predictor series.

## Source integrity and traceability

Official source URL recorded in the existing source ledger: https://dgms.gov.in/writereaddata/UploadFile/Coal_2015.pdf. The existing project copy is `indian_coal_safety_data/subsidiary_source_verification_2013_2016_20261027/sources/DGMS_Statistics_of_Mines_Coal_2015.pdf` (SHA-256 `5a20685a57b09739486f807b6fc0ffab544baec61bd1cd3ecfcfe3be813b94e0`). The supplied file `/Users/bhavyadavid/Downloads/Data 2015.pdf` has SHA-256 `3df99e5dfcb98906eef27eb83440035079e34cbe651efe5e3a105ab8ae62b79a`. The hashes differ, but the extracted text on the relevant table pages (PDF pages 16, 19, 78, 79, 83 and 84) matches between the two files. The supplied PDF metadata does not establish a publication date; therefore point-in-time availability of these features before a forecast date remains unverified.

The report’s introductory notes say its production/employment statistics are based on statutory mine returns and caution that returns may be late or missing. Missing reporting must not be interpreted as zero.

## Files created

- `dgms_2015_accident_source_comparison.csv` — 40 source/measure rows, including subsidiaries, separate CIL and national controls, candidate values and source locators.
- `dgms_2015_exposure_candidate_values.csv` — 18 employment/man-shift records, including separate CIL control rows.
- `dgms_2015_source_use_assessment.md` — findings, limitations and recommended use.

## Recommendation

Use the report now for source-vintage comparison and documented 2015 exposure evidence. Keep all versions in a source-observation layer, maintain the existing eligible target unchanged, and do not train from a one-year exposure snapshot. Before using employment or man-shifts predictively, establish comparable values for multiple years and their publication timing relative to each forecast origin.
