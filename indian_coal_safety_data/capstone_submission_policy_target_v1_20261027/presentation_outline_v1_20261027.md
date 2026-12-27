# MineSight capstone presentation outline — policy-target version

## Slide 1 — Title
Explainable AI-Based Accident Risk Prediction and Safety Decision Support for Indian Coal Mines. Introduce MineSight as an Indian-only research prototype.

## Slide 2 — Problem and motivation
Explain the need for source-aware historical safety analysis and cautious forecasting. Clarify that the project predicts fatal-accident counts, not mine safety certification.

## Slide 3 — Research objective
State the unit (CIL subsidiary-calendar year), one-year horizon, fatal-accident count target, and exclusion of CIL aggregate rows from subsidiary modeling.

## Slide 4 — Indian data sources
Show DGMS and Ministry of Coal source editions and the Lok Sabha Question 181 mine-record source. Mention that different observation levels remain separate.

## Slide 5 — Source-aware data policy
Show treatment of conflicts, provisional and partial periods, missing/unlisted values, and the 2022 lineage error. Emphasize that missing is not zero.

## Slide 6 — What data is eligible
Display 110 eligible target rows across 1999–2020 with a coverage-by-year chart. Mark gaps rather than drawing a continuous series.

## Slide 7 — Model design
Show exact one-year lag, subsidiary identity, Poisson regression, persistence baseline, and training-period mean baseline. Mention that features are fitted using training data only.

## Slide 8 — Chronological evaluation
Show train target years 2000–2006 (52 samples), test target years 2007–2009 (23 samples), and the 7/8/8 annual test coverage. State that no random split was used.

## Slide 9 — Results
Table or bar comparison of MAE, RMSE, and mean Poisson deviance for persistence, training mean, and Poisson. State clearly that one small test block is exploratory and does not prove reliable generalization.

## Slide 10 — Explainability
Show a real Poisson coefficient/contribution decomposition for one supported historical hindcast. Label the method as coefficient-based, not SHAP. Explain that it is not causal.

## Slide 11 — MineSight application
Demonstrate Overview, Historical Hindcast, Subsidiary Data, Mine Records, and Methods & Sources. Distinguish model estimates from observed values.

## Slide 12 — Limits and next evidence
State no eligible targets after 2020, no current-year forecast, no complete mine-year roster/zero-event observations, and no consistent subsidiary exposure panel. List the source evidence needed next.

## Slide 13 — Conclusion and questions
Summarize the completed Indian-only predictive prototype and invite questions. Do not claim operational readiness or publication-level validation.

### Presenter safeguards
- Do not show legacy MSHA charts, model metrics or SHAP files.
- Do not call 502 accident-listed mine rows a complete mine roster.
- Do not describe the 110-row target as a complete panel.
- Do not say the Poisson model is proven superior; describe only the observed result on the 23-row hindcast.
- Do not present the 2007–2009 retrospective hindcast as a forecast issued at that time; lag publication availability is unverified.
