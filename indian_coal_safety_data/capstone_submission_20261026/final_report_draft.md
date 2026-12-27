# Explainable AI-Based Accident Risk Prediction and Safety Decision Support System for Coal Mines

## MCA capstone report draft

### Abstract

This project develops and demonstrates a source-aware, Indian-only forecasting workflow for coal-mine safety statistics. The available mine-wise parliamentary annexure contains 502 accident-listed mine/state/year observations for 2020–2024, but it does not establish complete operating-mine coverage or zero-event mine-years. Accordingly, this capstone does not train a mine-level risk model. Instead, it evaluates one-year-ahead fatal-accident-count forecasting at the CIL subsidiary-year level using eight subsidiaries and official DGMS/Ministry source tables. A pooled Poisson regression using subsidiary identity and the previous calendar year's fatal-accident count is compared with a persistence baseline in chronological evaluation. On 56 test observations from 2017–2023, persistence achieves MAE 1.9643 and RMSE 2.7839, while Poisson regression achieves MAE 2.5859 and RMSE 2.9963; Poisson has lower mean Poisson deviance (2.5420 versus 6.2815). Since neither method dominates across metrics and source-vintage conflicts remain, results are reported as a limited demonstration rather than evidence of operational predictive superiority. A local web application displays subsidiary trends, forecasts and model contributions, and separately explores mine-level accident records.

**Keywords:** Indian coal mines, fatal accidents, temporal validation, Poisson regression, source provenance, explainable AI.

### 1. Introduction

Mining safety decisions benefit from reliable historical reporting and carefully evaluated forecasts. A central design requirement for MineSight is that the final thesis use Indian coal-safety information only. Project inspection found that the original working pipeline and saved results were based on non-Indian MSHA records. Those files were preserved, but excluded from this Indian capstone pipeline, evaluation, interface and reported results.

The Indian data available in the project has two distinct levels. The historical company data contains annual statistics for CIL subsidiaries and CIL aggregates. A separate parliamentary annexure lists mine-wise accident records for 2020–2024. The mine annexure's source report does not establish a complete operating-mine roster or show how mines with no reported accident are represented. Missing mine rows therefore cannot be labeled as zero. The prediction experiment is consequently limited to subsidiary-year counts.

### 2. Data sources and preparation

The historical series combines directly cited DGMS/Ministry source-table values for 1999–2016 with the directly inspected Ministry of Coal source values recorded in the project verification ledger for 2017–2023. It contains 200 rows: eight subsidiaries across 25 years. Each row retains source organization, document, table, page, URL, status, and known issue notes. CIL aggregate rows are excluded from model fitting.

The separate Lok Sabha Question 181 extraction contains 502 mine/state/year records for 2020–2024. It retains fatal accidents, fatalities, serious injuries associated with fatal accidents, serious accidents, and serious injuries associated with serious accidents as five distinct measures. The source extraction report documents checks against the rendered parliamentary PDF. This dataset is available for descriptive exploration, not as a complete mine-risk training frame.

Datasets A and B overlap in their company-year observations; D mixes national, company and subsidiary levels; C is mine-level. They remain separate. Source-specific values are not averaged or silently corrected. The source selection used to produce the model panel is documented and alternatives remain in a discrepancy register.

### 3. Prediction methodology

The unit of prediction is one of eight CIL subsidiaries in a target calendar year. The outcome is the fatal-accident count in year *t+1*. Features are the subsidiary identity and its fatal-accident count for year *t*. Fatalities, serious accidents and injuries are not substituted for the target. No exposure, production or workforce values are fabricated or joined across incompatible reporting periods.

Targets from 2000–2016 (136 subsidiary-year observations) form the training candidate. Targets from 2017–2023 (56 observations) form a chronological out-of-time test candidate. The 2024–2025 period remains outside the scored evaluation. Categorical encoding and standardization are fitted on training data only. No random split is used.

Two count forecasts are compared: (1) persistence, equal to the previous year's count; and (2) a regularized Poisson regression with a log link, subsidiary indicators and standardized lag-1 count. The model is deliberately simple given only eight independent companies. The evaluation is retrospective and uses annual source values; exact publication availability dates are not sufficiently established to claim operational issue-time forecasts.

### 4. Results

| Model | Test observations | MAE | RMSE | Mean Poisson deviance |
|---|---:|---:|---:|---:|
| Persistence baseline | 56 | 1.9643 | 2.7839 | 6.2815 |
| Pooled Poisson regression | 56 | 2.5859 | 2.9963 | 2.5420 |

Persistence has lower MAE and RMSE, whereas the Poisson model has lower mean Poisson deviance. The analysis therefore does not claim that the fitted model consistently improves forecasts over persistence. The results are conditional on the selected source vintages. In particular, 2021 has different Ministry and DGMS totals, 2022 includes an earlier stale/misaligned candidate panel and a DGMS/Ministry CCL difference, and several earlier source conflicts remain unresolved.

The refitted Poisson model produces 2024 expected-count demonstrations from 2023 information. These predictions are not observed outcomes and are not included in the evaluation. Full-year 2024 Ministry subsidiary counts sum to 23 while the published CIL aggregate is 22. Available 2025 data are through November. The two years remain held out.

### 5. Explainability and application

The Poisson regression's log-linear form permits exact coefficient and local contribution decomposition. A forecast page displays subsidiary identity and previous-year count contributions on the log expected-count scale. Contributions describe the fitted model association and do not establish causal effects.

The web application has an overview, a subsidiary history view, an Indian company-level forecast demonstration, a separate mine-record explorer, and methods/source limitations. It loads only the new Indian model and Indian datasets. It does not load the legacy MSHA model files or database for the final interface.

### 6. Limitations

The sample contains only eight independent subsidiaries. Historical official publications disagree for multiple years; the selected source policy makes the exercise reproducible but does not settle the true/revised value. Counts are not exposure-adjusted risk rates. Feature availability at the actual forecast issue date is not fully documented. Mine-level prediction remains unsupported without stable mine IDs, annual operating mine rosters, explicit zero-event observations, aligned exposure and pre-period predictors. The metric tradeoff does not establish a superior forecasting model.

### 7. Conclusion and future work

The project demonstrates an Indian-only, chronological subsidiary-level forecasting workflow with source provenance, a persistence baseline, Poisson regression and model-faithful explanation. It also makes the verified mine-level parliamentary records accessible without treating absent mines as zero. The evidence supports an academic prototype, not an operational safety score or a validated mine-level prediction system. Further work should reconcile official source vintages, verify publication timing, obtain aligned Indian workforce/exposure data and establish complete mine-year coverage before making stronger forecasting claims.

### References

1. Directorate General of Mines Safety. *Annual Report 2006*, Tables 2.8–2.9. [Official PDF](https://www.dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2006.pdf).
2. Directorate General of Mines Safety. *Annual Report 2012*, Tables 2.8–2.9. [Official PDF](https://dgms.gov.in/writereaddata/UploadFile/DGMS_AR_2012636047836501628259-12.pdf).
3. Directorate General of Mines Safety. *Annual Report 2024*, Table 2.8. [Official PDF](https://dgms.gov.in/writereaddata/UploadFile/AR_2024_Final_16122025.pdf).
4. Ministry of Coal. *Annual Report 2018–19*, Table 4. [Official PDF](https://coal.gov.in/sites/default/files/2019-11/chap11AnnualReport1819en.pdf).
5. Ministry of Coal. *Annual Report 2019–20*, Table 4. [Official PDF](https://coal.gov.in/sites/default/files/2019-11/chap11AnnualReport1920en.pdf).
6. Ministry of Coal. *Annual Report 2021–22*, Table 4. [Official PDF](https://coal.gov.in/sites/default/files/2022-03/chap14AnnualReport2022en.pdf).
7. Ministry of Coal. *Annual Report 2022–23*, Table 4. [Official PDF](https://coal.gov.in/sites/default/files/2023-03/chap14AnnualReport2023en.pdf).
8. Ministry of Coal. *Annual Report 2023–24*, Tables 3–4. [Official PDF](https://coal.gov.in/sites/default/files/2024-07/chap14AnnualReport2024en2.pdf).
9. Ministry of Coal. *Annual Report 2025–26*, Table 4. [Official PDF](https://coal.gov.in/sites/default/files/2026-02/chap14AnnualReport2026en.pdf).
10. Lok Sabha. Question 181 annexure, mine-wise coal mine accidents, 2020–2024. [Official PDF](https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals).

> This report is a draft for academic review. Replace any institutional formatting requirements and verify all citations against the page locators in the source ledgers before submission. It intentionally reports limitations and source conflicts rather than concealing them.
