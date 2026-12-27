# Live application smoke test

**Date:** 26 October 2026

## Passed checks

- `backend.india_app:app` started on `127.0.0.1:8001`.
- `GET /api/india/health` returned healthy with the Indian-only scope and both model and panel available.
- `GET /api/india/overview` returned a 200-row, 8-subsidiary source panel covering 1999–2023 and 502 separate mine-level source records for 2020–2024.
- `GET /api/india/company-series?subsidiary=SECL` returned 25 rows.
- `GET /api/india/mine-records?year=2024&limit=5` returned five records.
- `POST /api/india/predict` for SECL returned a 2024 expected fatal-accident count of 4.9334, prior-year persistence value 3, and two model contribution terms. This is a model output, not an observed 2024 outcome.
- Vite started on `127.0.0.1:5173`; `/` returned HTTP 200 HTML and `/api/india/health` through its configured proxy returned HTTP 200.
- `npm run build` succeeded.
- Five targeted India pipeline/API tests passed.

## Not completed

Browser automation is disabled by the current Work settings. The HTML and API proxy were checked over HTTP, but the rendered React page and click-through interaction were not visually inspected. The app is ready for manual browser review.
