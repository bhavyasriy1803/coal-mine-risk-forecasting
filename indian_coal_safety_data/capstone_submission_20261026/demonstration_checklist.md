# MineSight demonstration checklist

## Before the demo

- [ ] From the project root, run `venv/bin/python ml/india_pipeline.py` to reproduce the Indian-only source panel, fit/evaluate the model and refresh the new capstone outputs.
- [ ] Start the API: `venv/bin/uvicorn backend.india_app:app --host 127.0.0.1 --port 8001`.
- [ ] In another terminal, start the UI: `cd frontend && npm run dev`.
- [ ] Open `http://localhost:5173`; check the status chip says Indian data and model artifacts loaded.
- [ ] If API returns unavailable, verify that the pipeline command finished and that port 8001 is free.

## Suggested walkthrough

1. **Overview:** state that the prediction unit is a CIL subsidiary-year; show eight subsidiaries, 200 source-panel rows and the separate 502 mine accident records.
2. **Historical trend:** select a subsidiary; explain fatal accidents versus fatalities.
3. **Forecast demo:** select a subsidiary, generate the 2024 next-year model estimate, then compare to persistence. Say these are model estimates, not observed 2024 results.
4. **Explainability:** show actual Poisson log-mean contributions and explain that they are associative, not causal.
5. **Evaluation:** disclose 136 training rows and 56 out-of-time test rows. Explain that persistence has better MAE/RMSE and Poisson lower deviance; no winner across metrics.
6. **Mine records:** filter the Lok Sabha table by year/name and show the five independent measures. Explicitly state that absent mines are unknown, not zero.
7. **Sources and limitations:** show source-vintage conflicts, 2024 aggregate mismatch, 2025 partial-year status, and why the app makes no mine-level risk claim.

## Do not claim

- Do not quote the legacy US/MSHA README/model scores/notebook as Indian results.
- Do not call the company model a mine-level predictor.
- Do not describe fatal-accident counts as fatalities, accident rates, or probabilities.
- Do not call the 2024 demonstration forecast an actual outcome.
- Do not interpret missing mine records as zero events.
