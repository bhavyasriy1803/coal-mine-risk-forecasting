# Mine-name review: Lok Sabha Question 181 extraction

**Reviewed:** 2026-10-26  
**Dataset reviewed:** lok_sabha_q181_mine_accidents_2020_2024.csv  
**Dataset SHA-256 at review:** a202b7765c9de211a238b52ff92bf398f2b637cfa04ebab9e805936740fbdc6c  
**Source context:** Lok Sabha Question 181 Annexure I, printed pages 4-17. Original source copy and the extracted dataset were left unchanged.

## The 10 flagged rows

| Original mine name | State as printed | Year | PDF page | Flag reason |
|---|---|---:|---:|---|
| KUMDA 7&8 INCLIE | Chhattishgarh | 2021 | 4 | Source name appears truncated or misspelled; retained verbatim. |
| JHILIMILI | Chhattishgarh | 2023 | 5 | Possible same-mine variant of the 2024 “Jhilimili UG Mine” row. |
| Jhilimili UG Mine | Chhattishgarh | 2024 | 5 | Possible same-mine variant of the 2023 “JHILIMILI” row; 2024 is provisional. |
| AMALGAMATED MURAIDIH PHULARITAND COLLIER | Jharkhand | 2022 | 6 | Possible truncated variant of the 2023 abbreviated name. |
| AMALGAMATED MURAIDIH PHULARITAND COLL. | Jharkhand | 2023 | 7 | Possible abbreviated variant of the 2022 name. |
| JAMUNA 1&2 MINE | Madhya Pradesh | 2021 | 8 | Possible same-mine variant of the 2024 name. |
| JAMUNA 1&2 MINE | Madhya Pradesh | 2022 | 8 | Possible same-mine variant of the 2024 name. |
| JAMUNA 1 & 2 UG MINE | Madhya Pradesh | 2024 | 9 | Possible same-mine variant of the 2021-2022 name; 2024 is provisional. |
| KALYANAI KHANI OCP MINE | Telangana | 2022 | 13 | Possible spelling variant / same-year duplicate candidate. |
| KALYANI KHANI OCP | Telangana | 2022 | 13 | Appears alongside the preceding row with identical five measures; possible alias or duplicate. |

## Official-source findings

No formal mine-renaming notice was found in the official sources checked. The evidence supports spelling, abbreviation, and name-form variants; it does not document a formal rename history. Matching conclusions below are physical-identity assessments from the mine name, operator, location, and mine type where available.

### Kumda

The official DGMS 2015 accident report itself uses the exact string “KUMDA 7&8 INCLIE” and identifies the owner as South Eastern Coalfields Ltd., district Surajpur, Chhattisgarh. The Coal Ministry 2018-19 underground mine star-rating list uses “Kumda 7/8 Inclines” and identifies SECL. These sources support that the extracted row refers to the SECL Kumda 7/8 mine; the unusual spelling is present in an official record and must not be silently corrected. ([DGMS accident report](https://dgms.gov.in/writereaddata/UploadFile/Coal_2015.pdf); [Coal Ministry star-rating list](https://coal.gov.in/sites/default/files/2021-05/Result-of-Star-Rating-base-2018-19.pdf))

**Assessment:** Confident physical-mine mapping to Kumda 7/8 Inclines is supported. There is only one Kumda candidate in this 2020-2024 CSV, so this does not create an across-year pair in the current extract.

### Jhilimili

The Government of India 2019-20 underground mine star-rating list names “Jhilimili UG” under South Eastern Coalfields Ltd. This agrees with the state and distinctive mine name in both extracted rows; “UG Mine” is a descriptive expansion of the same name. ([Coal Controller star-rating list](https://starrating.coal.gov.in/policy/result-star-rating2019-20.pdf))

**Assessment:** The 2023 “JHILIMILI” and 2024 “Jhilimili UG Mine” records can be confidently linked to the same physical SECL mine for longitudinal entity matching. Keep the source strings and provisional status intact; the 2024 measure remains provisional.

### Amalgamated Muraidih-Phularitand

BCCL’s official grade notifications list “AMALGAMATED MURAIDIH-PHULARITAND COLLIERY” in Barora Area as an OCP, including in the 2023-24 and 2025-26 notifications. That standardized name accounts for the common stem in the 2022 and 2023 accident-table labels. ([BCCL 2023-24 grade notification](https://www.bcclweb.in/files/2023/04/Grade_Notification_Book_2023-24.pdf); [BCCL 2025-26 grade notification](https://www.bcclweb.in/files/2025/04/Grade_Notification_Book_2025-26.pdf))

**Assessment:** The 2022 “...COLLIER” and 2023 “...COLL.” rows can be confidently linked to the same BCCL physical mine. The source omits or abbreviates the final word differently; preserve the original labels in the extracted data.

### Jamuna 1&2

Government star-rating records list “JAMUNA 1&2 UG MINE” as an SECL underground mine in the 2018-19 list, “Jamuna 1 &2 Mine” as SECL in 2019-20, and “Jamuna 1&2 Mine” as SECL in 2022-23. The same named mine and operator support the extracted spelling/spacing and “UG” variation. ([Coal Ministry 2018-19 list](https://coal.gov.in/sites/default/files/2021-05/Result-of-Star-Rating-base-2018-19.pdf); [2019-20 list](https://starrating.coal.gov.in/policy/result-star-rating2019-20.pdf); [2022-23 list](https://starrating.coal.gov.in/policy/result-star-rating2022-23.pdf))

**Assessment:** The 2021 and 2022 “JAMUNA 1&2 MINE” rows and 2024 “JAMUNA 1 & 2 UG MINE” row can be confidently linked to one physical SECL mine across years. Do not change the source names in the CSV.

### Kalyan Khani OCP

An official Ministry of Environment, Forest and Climate Change amendment clearance hosted in SCCL’s official environmental-documents area identifies the project as “Kalyan Khani OCP,” in Mancherial, Telangana. SCCL’s monitoring report also identifies “Kalyan Khani OCP,” Mandamarri Area. This supports mapping both 2022 accident-table spellings to the same named SCCL opencast mine. ([MoEF&CC amendment clearance](https://scclmines.com/env/docs/ECS/32008.pdf); [SCCL environmental monitoring report](https://scclmines.com/env/docs/ECS/320081.pdf))

**Assessment:** The two 2022 labels likely refer to the same physical mine, and the official project name is “Kalyan Khani OCP.” However, the annexure contains two separate same-year rows with identical measures (0, 0, 0, 1, 1). The available mine-name sources establish the likely identity but do not establish whether these are duplicate entries or two distinct serious-accident counts at one mine. Retain both source rows and do not sum or model them as two different mines until the underlying DGMS event records or another authoritative row-level source resolves this.

Do not confuse Kalyan Khani OCP with SCCL’s separately named “Kalyani Khani-6 Incline,” an underground project. Similar words alone are not sufficient to equate those operations. ([SCCL feasibility report for Kalyani Khani-6 Incline](https://scclmines.com/scclnew/images/nits/EOIKK615.05.20191.pdf))

## Matching recommendation

- **Safe cross-year physical-mine links:** JHILIMILI (2023) ↔ Jhilimili UG Mine (2024); the two Muraidih-Phularitand labels (2022 ↔ 2023); and Jamuna 1&2 Mine (2021, 2022, 2024). The evidence supports one physical mine in each group.
- **Single-row canonical mapping:** KUMDA 7&8 INCLIE (2021) maps to SECL Kumda 7/8 Inclines, but there is no second Kumda row in this dataset to link across years.
- **Same physical mine but unresolved record duplication:** KALYANAI KHANI OCP MINE and KALYANI KHANI OCP (both 2022) likely refer to SCCL’s Kalyan Khani OCP, but do not treat both as independent mines or deduplicate their counts without resolving the underlying events.
- The CSV remains byte-for-byte unchanged. This report records identity findings only; it does not rename, merge, remove, or recalculate any row.
