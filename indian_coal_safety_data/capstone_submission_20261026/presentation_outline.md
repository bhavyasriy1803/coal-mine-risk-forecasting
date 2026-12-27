# MCA capstone presentation outline

1. **Title and motivation** — Explainable AI-Based Accident Risk Prediction and Safety Decision Support System for Coal Mines; Indian coal safety context.
2. **Research question and scope** — next-calendar-year fatal-accident count at CIL subsidiary level; why this is narrower than mine-level risk.
3. **Indian data inventory** — A/B/C/D levels, years and sources; explain why they remain linked but separate.
4. **Data quality and provenance** — verified table transcriptions, reporting periods, source-vintage conflicts, 2024/2025 status.
5. **Target and features** — fatal accidents as a distinct event count; lag-1 count plus subsidiary identity; no fabricated exposure values.
6. **Leakage controls and temporal design** — train target years 2000–2016; test 2017–2023; held-out 2024–2025; no random split.
7. **Models** — persistence baseline and pooled Poisson regression; small-sample rationale.
8. **Actual evaluation** — 56 test observations; show MAE, RMSE and Poisson deviance; candidly note metric tradeoffs and source conditionality.
9. **Explainability** — log-linear coefficients and one forecast’s local contribution breakdown; association is not causality.
10. **System demo** — overview, selected subsidiary trend, 2024 forecast estimate, separate mine-record explorer.
11. **Limitations and ethics** — no mine roster/zero-event semantics/exposure; only eight subsidiaries; no operational safety decisions from this demo.
12. **Conclusion and future work** — source reconciliation, exposure data, mine IDs/rosters, and rolling-origin validation before stronger claims.

## Evidence artifacts to show

- `model_comparison.csv`
- `out_of_time_predictions.csv`
- `source_vintage_exceptions.csv`
- `company_year_selected_source.csv`
- `subsidiary_fatal_accident_trends.png`
