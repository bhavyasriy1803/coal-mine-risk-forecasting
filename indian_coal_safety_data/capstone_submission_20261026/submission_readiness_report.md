# Capstone submission readiness check

**Checked:** 26 October 2026  
**Scope:** Current Indian-only capstone implementation, data outputs, evaluation, documents and frontend build.

## Readiness summary

| Component | Status | Evidence |
|---|---|---|
| Indian source panel | Ready as a source-vintage-conditional demonstration | `company_year_selected_source.csv`: 200 rows, 1999–2023, 8 subsidiaries, no CIL aggregate, no duplicate entity-year keys. |
| Supervised forecasting table | Ready for the documented limited retrospective exercise | `company_year_model_samples.csv`: 192 rows, target years 2000–2023, exact one-year lag; 136 train and 56 chronological test rows. |
| Evaluation | Reproduced | Persistence MAE/RMSE 1.9643/2.7839; Poisson 2.5859/2.9963; Poisson deviance 2.5420 vs persistence 6.2815. No consistent winner. |
| Explanation | Ready for demonstration | Poisson coefficients and per-forecast log-mean contributions are generated from the fitted model; no causal claims. |
| Indian API | Endpoint behavior tested through FastAPI TestClient | Five India-specific tests passed, including overview, series, mine records and prediction routes. |
| Frontend | Production build ready | `npm run build` succeeded. Vite reported a >500 KB JavaScript chunk warning. |
| Live app/API startup | Passed | Indian API started on `127.0.0.1:8001`; live health, overview, subsidiary-series, mine-record and prediction/explanation requests returned successfully. Vite started on `127.0.0.1:5173`; app HTML and proxied API health both returned HTTP 200. |
| Rendered browser interaction | **Incomplete** | Browser automation is disabled in current Work settings, so interactive visual inspection was not possible. Frontend production build and direct HTTP checks passed. |
| Documentation | Draft set complete | Dataset, EDA, methodology, evaluation, XAI, limitations, final report, source register, checklist and slide outline are present. |
| Thesis-quality outcome | Limited prototype only | Eight independent subsidiaries and unresolved official source-vintage conflicts; persistence outperforms Poisson on MAE/RMSE. Not a validated mine-level risk system. |

## Verification details

- Rebuilt the Indian pipeline with `LOKY_MAX_CPU_COUNT=4 venv/bin/python ml/india_pipeline.py`.
- Ran `LOKY_MAX_CPU_COUNT=4 venv/bin/pytest tests/test_india_capstone.py -q`: **5 passed**. Two dependency deprecation warnings came from Starlette/httpx.
- Ran `cd frontend && npm run build`: **succeeded** with the Vite chunk-size warning.
- The Indian CSV inventory covers **711 pre-existing CSV files outside this new capstone folder**. It records shape, missing cells, exact duplicate rows, and intended role. The mine-level Q181 file is marked separate descriptive display only; the mixed-level 155-row file is explicitly excluded from model fitting.
- The model script reads no `data/raw/` files and writes its new model/output files only in this capstone folder. It does not call `run_pipeline.py` or write the legacy `models/` or `data/processed/` outputs.

## Remaining before calling the app demo fully ready

1. If visual sign-off is required, open the running app in a browser and inspect overview, a subsidiary series, forecast/explanation, and mine-record search. Browser automation was unavailable in this session.
2. If time permits, split the frontend bundle to remove the size warning; this is a performance polish item, not a build failure.

## Remaining research limitations

- DGMS/Ministry source conflicts remain. The evaluation is conditional on the documented source policy.
- The 2024 CIL/subsidiary total mismatch and partial-period 2025 data remain held out.
- The mine-wise source does not establish a complete roster, zero-event mine-years, stable IDs for all names or matched exposure, so mine-level prediction is not supported.
- Exact publication-time feature availability is incomplete; retrospective temporal evaluation is not equivalent to a real-time issued forecast.
- Do not report the legacy MSHA metrics or artifacts as Indian results.
