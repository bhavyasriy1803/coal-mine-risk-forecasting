"""MineSight India API — policy target v3, exposure-adjusted risk and a calibrated outlook.

Run with: venv/bin/uvicorn backend.india_app:app --host 127.0.0.1 --port 8002  (or ./start_demo.sh)

Serves only Indian sources: fatal-accident target table v3 (policy incl. Amendments A1
and A2), DGMS Statistics of Mines Vol. I exposure data, saved results of
ml/evaluation/evaluate_v3.py, and the Lok Sabha Q181 mine table. Nothing is fitted
at request time; every number shown traces to a file listed in /api/india/source-info.
Every endpoint except health and sign-in needs a signed-in user (backend/india_auth.py).

Earlier versions: v2 app logic is in git history; the superseded 200-row app is
archived in archive/superseded_indian_versions/backend/.
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from scipy.stats import binomtest, chi2, poisson

from backend.india_auth import require_user, router as auth_router

ROOT = Path(__file__).resolve().parents[1]
INDIA = ROOT / "indian_coal_safety_data"
V3 = INDIA / "fatal_accident_target_table_v3_20261028"
TARGET_PATH = V3 / "fatal_accident_target_table.csv"
VIEWS_PATH = V3 / "other_outcome_views_v3.csv"
SOM_DIR = INDIA / "dgms_statistics_of_mines_vol1_20261028"
SOM_PANEL_PATH = SOM_DIR / "som_vol1_subsidiary_year_candidate_2010_2015.csv"
SOM_MANIFEST_PATH = SOM_DIR / "som_vol1_source_manifest.csv"
SANKET_MANIFEST_PATH = INDIA / "sanket_2016_2022_extraction_20261028/sanket_source_manifest.csv"
EVAL = INDIA / "evaluation_v3_20261028"
COUNT_METRICS_PATH = EVAL / "A_v3_lagFA_2010_2022_metrics.csv"
COUNT_SUMMARY_PATH = EVAL / "A_v3_lagFA_2010_2022_summary.csv"
EXPOSURE_METRICS_PATH = EVAL / "C_v3_exposure_metrics.csv"
EXPOSURE_SUMMARY_PATH = EVAL / "C_v3_exposure_summary.csv"
PREDICTIONS_PATH = EVAL / "C_v3_exposure_predictions.csv"
SAMPLES_PATH = EVAL / "C_v3_modelling_samples.csv"
PAIRWISE_PATH = EVAL / "pairwise_vs_rolling_3yr.csv"
HORIZON_PATH = EVAL / "outlook_horizon_errors.csv"
CALIBRATION_PATH = EVAL / "outlook_interval_calibration.csv"
MANIFEST_PATH = EVAL / "manifest.json"
MINE_PATH = INDIA / "mine_level/lok_sabha_q181_mine_accidents_2020_2024.csv"
CAUSES_PATH = INDIA / "sanket_2016_2022_extraction_20261028/sanket_cause_tables_2016_2022.csv"
SHAP_DIR = INDIA / "explainability_shap_20261028"
SHAP_ROLLING_PATH = SHAP_DIR / "shap_rolling_2010_2022.csv"
SHAP_OUTLOOK_PATH = SHAP_DIR / "shap_outlook_2023.csv"
SHAP_IMPORTANCE_PATH = SHAP_DIR / "shap_global_importance.csv"
SHAP_MANIFEST_PATH = SHAP_DIR / "manifest.json"
HYPOTHESIS_DETAILS_PATH = INDIA / "hypothesis_tests_20261102/hypothesis_details.json"
SHAP_FEATURES = ["subsidiary", "lag1_fatal_accidents", "lag1_serious_accidents", "lag1_serious_injuries"]
SHAP_CAUTION = ("SHAP shows how the Gradient Boosting model arrives at its prediction. It is not evidence that a "
                "factor causes accidents, and this model is not more accurate than a 3-year average.")
SUBSIDIARIES = ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL"]
SUB_PATTERN = "^(BCCL|CCL|ECL|MCL|NCL|NEC|SECL|WCL)$"
PRIMARY_MODEL = "GLM offset: subsidiary effects"
BENCHMARK = "Rolling 3-year mean"
BASELINES = [BENCHMARK, "Persistence (prior year)"]
OUTLOOK_WINDOW = 3          # years averaged by the outlook (the benchmark method)
OUTLOOK_MIN_YEARS = 2       # eligible years needed in that window, as in the horizon evaluation
FUTURE_CAUSE_MIN_ACCIDENTS = 20  # fewer past fatal accidents than this: cause split flagged as uncertain
DISCLAIMER = ("Decision support only: expected counts at subsidiary level, not a safety rating and not a "
              "substitute for professional safety assessment.")
HINDCAST_NOTE = ("Retrospective hindcast: the model was fitted only on earlier years. Publication dates of the "
                 "DGMS sources are unverified, so this is not a forecast of what could have been known at the time.")


def _json_records(frame: pd.DataFrame) -> list[dict]:
    return [{k: (None if pd.isna(v) else v.item() if hasattr(v, "item") else v) for k, v in row.items()}
            for row in frame.to_dict("records")]


def _require(*paths: Path) -> None:
    missing = [str(p.relative_to(ROOT)) for p in paths if not p.exists()]
    if missing:
        raise HTTPException(status_code=503, detail=f"Required data file missing: {', '.join(missing)}")


@lru_cache(maxsize=None)
def _csv(path: Path) -> pd.DataFrame:
    _require(path)
    return pd.read_csv(path)


def _target() -> pd.DataFrame:
    return _csv(TARGET_PATH)


def _data_end_year() -> int:
    return int(_target().reporting_year.max())


def _longest_run(years) -> list[int]:
    """[first, last] of the longest run of consecutive years."""
    best, cur = [], []
    for y in sorted(int(v) for v in years):
        cur = cur + [y] if cur and y == cur[-1] + 1 else [y]
        if len(cur) > len(best):
            best = cur
    return [best[0], best[-1]] if best else []


app = FastAPI(
    title="MineSight India — Coal Mine Safety Research Prototype",
    description="Indian-only, source-policy-eligible fatal-accident analysis with exposure-adjusted risk and a calibrated outlook.",
    version="3.0.0-policy-target-v3",
    dependencies=[Depends(require_user)],
)
app.include_router(auth_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:5174", "http://127.0.0.1:5174"],
    allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["*"],
)


class HindcastRequest(BaseModel):
    subsidiary: str = Field(..., pattern=SUB_PATTERN)
    forecast_year: int = Field(..., ge=2013, le=2016)


class ScenarioRequest(BaseModel):
    subsidiary: str = Field(..., pattern=SUB_PATTERN)
    manshifts_million: float = Field(..., gt=0, le=40)


class ForecastRequest(BaseModel):
    subsidiary: str = Field(..., pattern=SUB_PATTERN)


@app.get("/api/india/health")
def health():
    return {
        "status": "healthy",
        "application_scope": "Indian coal safety only",
        "target_table": "fatal_accident_target_table_v3_20261028",
        "panel_available": TARGET_PATH.exists(),
        "model_available": all(p.exists() for p in (COUNT_SUMMARY_PATH, PREDICTIONS_PATH, SAMPLES_PATH, HORIZON_PATH)),
        "model_mode": "retrospective hindcast and calibrated outlook from data ending " + str(_data_end_year()),
    }


@app.get("/api/india/overview")
def overview():
    target = _target()
    per_year = target.groupby("reporting_year").agg(subsidiaries=("entity_name", "nunique"),
                                                    fatal_accidents=("fatal_accidents", "sum")).reset_index()
    complete = per_year[per_year.subsidiaries == len(SUBSIDIARIES)]
    seven_plus = per_year[per_year.subsidiaries >= 7]
    mine = _csv(MINE_PATH)
    return {
        "title": "MineSight — Indian Coal Mine Safety",
        "panel": {
            "rows": int(len(target)),
            "version": "v3 (DGMS statutory precedence: Statistics of Mines 2010–2015, SANKET 2016–2022)",
            "admitted_by": target.admitted_by.value_counts().to_dict(),
            "subsidiaries": SUBSIDIARIES,
            "first_year": int(target.reporting_year.min()),
            "last_year": _data_end_year(),
            "observation_level": "CIL subsidiary-year",
            "target_measure": "fatal accidents (events), not fatalities",
            "complete_years": [int(y) for y in complete.reporting_year],
            "years_with_7_or_more": [int(y) for y in seven_plus.reporting_year],
            "longest_run_7_or_more": _longest_run(seven_plus.reporting_year),
        },
        # Totals only where all eight subsidiaries are eligible; other years show coverage only.
        "yearly": _json_records(per_year.assign(
            fatal_accidents=np.where(per_year.subsidiaries == len(SUBSIDIARIES), per_year.fatal_accidents, np.nan))),
        "headline": {
            "count_models_2010_2022": _json_records(_csv(COUNT_METRICS_PATH)),
            "exposure_models_2013_2016": _json_records(_csv(EXPOSURE_METRICS_PATH)),
        },
        "mine_level": {"rows": int(len(mine)), "years": sorted(int(y) for y in mine.year.unique()),
                       "observation_level": "accident-listed mine/state/year records",
                       "zero_event_roster_available": False},
        "limitations": [
            "Results are for each subsidiary as a whole, not for individual mines.",
            f"Verified data end in {_data_end_year()}; DGMS has not yet published final figures for later years.",
            "Manshifts (amount of work) are available only for 2010–2015, so the exposure model is tested on 2013–2016 only.",
            "On 2010–2022, simple 3–5 year averages predicted better than the machine-learning models.",
            "DGMS reports appear some time after the years they cover, so past tests show how well the methods fit, not what could have been predicted at the time.",
            "Differences between subsidiaries describe what happened; they do not show what causes accidents.",
            "A year with no verified data is shown as missing, never as zero accidents.",
        ],
    }


@app.get("/api/india/companies")
def companies():
    return {"subsidiaries": SUBSIDIARIES}


@app.get("/api/india/company-series")
def company_series(subsidiary: str = Query(..., pattern=SUB_PATTERN)):
    target = _target()
    rows = target[target.entity_name == subsidiary][[
        "reporting_year", "fatal_accidents", "admitted_by", "source_document_title", "source_page_locator",
        "source_status"]].rename(columns={"reporting_year": "year"})
    views = _csv(VIEWS_PATH)
    other = views[(views.subsidiary == subsidiary) & views.status.str.startswith("eligible")]
    other = other.pivot_table(index="year", columns="measure", values="value").reset_index()
    som = _csv(SOM_PANEL_PATH)
    som = som[som.subsidiary == subsidiary][["year", "manshifts_total", "total_employment_incl_contract"]]
    out = rows.merge(other, on="year", how="outer").merge(som, on="year", how="outer").sort_values("year")
    out["fatal_accidents_per_million_manshifts"] = out.fatal_accidents / out.manshifts_total * 1e6
    return {"subsidiary": subsidiary, "records": _json_records(out),
            "note": "Blank cells are not zero: the value is unavailable or not policy-eligible for that year."}


def _rates() -> tuple[pd.DataFrame, float]:
    """Per-subsidiary fatal-accident rate per million prior-year manshifts with exact Poisson 95% CIs.

    Equals the unpenalised exposure-offset GLM with subsidiary effects (closed form, verified in
    tests/test_exposure_models.py)."""
    s = _csv(SAMPLES_PATH)
    g = s.groupby("subsidiary").agg(fatal_accidents=("fatal_accidents", "sum"), exposure=("exposure_lag1", "sum"),
                                    years=("year", "count")).reset_index()
    g["manshifts_million"] = g.exposure / 1e6
    g["rate_per_million_manshifts"] = g.fatal_accidents / g.manshifts_million
    g["ci95_low"] = [chi2.ppf(0.025, 2 * y) / 2 / e if y > 0 else 0.0 for y, e in zip(g.fatal_accidents, g.manshifts_million)]
    g["ci95_high"] = [chi2.ppf(0.975, 2 * y + 2) / 2 / e for y, e in zip(g.fatal_accidents, g.manshifts_million)]
    pooled = float(s.fatal_accidents.sum() / s.exposure_lag1.sum() * 1e6)
    g["rate_ratio_vs_all_cil"] = g.rate_per_million_manshifts / pooled
    return g.drop(columns="exposure"), pooled


@app.get("/api/india/risk-profile")
def risk_profile():
    rates, pooled = _rates()
    rates["ratio_ci95_low"] = rates.ci95_low / pooled
    rates["ratio_ci95_high"] = rates.ci95_high / pooled
    rates["comparison"] = np.select([rates.ci95_low > pooled, rates.ci95_high < pooled],
                                    ["above CIL average", "below CIL average"], "not distinguishable from CIL average")
    s = _csv(SAMPLES_PATH)
    return {
        "period": f"target years {int(s.year.min())}–{int(s.year.max())}, exposure = prior-year manshifts",
        "cil_rate_per_million_manshifts": round(pooled, 3),
        "subsidiaries": _json_records(rates.sort_values("rate_per_million_manshifts", ascending=False).round(3)),
        "method": "Exposure-offset Poisson GLM with subsidiary effects (unpenalised = total accidents / total manshifts); exact Poisson 95% intervals.",
        "interpretation": "A subsidiary is labelled above or below average only when its interval excludes the CIL rate. Differences are descriptive, not causal.",
    }


@app.get("/api/india/outlook")
def outlook(target_year: int = Query(..., ge=2023, le=2026)):
    """Expected fatal accidents per subsidiary for a year after the data, with calibrated ranges."""
    end = _data_end_year()
    horizon = target_year - end
    herr = _csv(HORIZON_PATH).set_index("horizon_years")
    if horizon not in herr.index:
        raise HTTPException(status_code=422, detail=f"No evaluated horizon of {horizon} years.")
    target = _target()
    window = target[target.reporting_year.between(end - OUTLOOK_WINDOW + 1, end)]
    rows = []
    for sub in SUBSIDIARIES:
        vals = window[window.entity_name == sub].sort_values("reporting_year")
        if len(vals) < OUTLOOK_MIN_YEARS:
            rows.append({"subsidiary": sub, "status": "insufficient data", "eligible_years_used": vals.reporting_year.tolist(),
                         "expected_fatal_accidents": None, "range_80pct": None, "range_90pct": None})
            continue
        mu = float(vals.fatal_accidents.mean())
        rows.append({"subsidiary": sub, "status": "ok", "eligible_years_used": vals.reporting_year.tolist(),
                     "values_used": vals.fatal_accidents.astype(int).tolist(),
                     "expected_fatal_accidents": round(mu, 2),
                     "range_80pct": [int(poisson.ppf(0.10, mu)), int(poisson.ppf(0.90, mu))],
                     "range_90pct": [int(poisson.ppf(0.05, mu)), int(poisson.ppf(0.95, mu))]})
    calib = _csv(CALIBRATION_PATH)
    metrics = _csv(COUNT_METRICS_PATH).set_index("model")
    return {
        "target_year": target_year,
        "data_end_year": end,
        "horizon_years": horizon,
        "method": f"{OUTLOOK_WINDOW}-year average of eligible fatal accidents ({end - OUTLOOK_WINDOW + 1}–{end}), the best-performing method in the 2010–2022 hindcast; Poisson ranges around it.",
        "subsidiaries": rows,
        "evidence": {
            "historical_mae_at_this_horizon": float(herr.loc[horizon, "mae"]),
            "historical_mae_by_horizon": _json_records(herr.reset_index()),
            "interval_calibration": _json_records(calib),
            "average_bias": float(metrics.loc[BENCHMARK, "bias_mean_predicted_minus_actual"]),
        },
        "caveats": [
            f"Built only from verified data up to {end}; years after that have no final DGMS figures yet.",
            "In the hindcast this method over-predicted by about "
            f"{metrics.loc[BENCHMARK, 'bias_mean_predicted_minus_actual']:.1f} accidents on average, because accidents have been falling.",
            "Ranges describe year-to-year chance variation around the expected count.",
            DISCLAIMER,
        ],
    }


@app.get("/api/india/model-info")
def model_info():
    manifest = json.loads(MANIFEST_PATH.read_text()) if MANIFEST_PATH.exists() else {}
    c = manifest.get("experiments", {}).get("C_v3_exposure_2013_2016", {})
    return {
        "target": "fatal accidents per CIL subsidiary per calendar year (target table v3)",
        "eligible_target_rows": int(len(_target())),
        "primary_model": PRIMARY_MODEL,
        "benchmark": BENCHMARK,
        "exposure": "manshifts worked in the previous year (DGMS Statistics of Mines Vol. I, Statement 1.5)",
        "features": ["log(prior-year manshifts) offset", "subsidiary identity"],
        "count_evaluation": "2010–2022 rolling origin, 100 test rows: persistence, rolling means, Poisson GLM, Gradient Boosting",
        "exposure_evaluation": "2013–2016 rolling origin, 31 rows common to all models",
        "dispersion": c.get("dispersion"),
        "count_metrics": _json_records(_csv(COUNT_METRICS_PATH)),
        "exposure_metrics": _json_records(_csv(EXPOSURE_METRICS_PATH)),
        "count_summary": _json_records(_csv(COUNT_SUMMARY_PATH)),
        "exposure_summary": _json_records(_csv(EXPOSURE_SUMMARY_PATH)),
        "pairwise": _json_records(_csv(PAIRWISE_PATH)),
        "current_forecast_available": False,
        "outlook_available": True,
        "point_in_time_availability_verified": False,
        "explanation_method": "subsidiary rate ratios from the exposure-offset Poisson GLM; not SHAP",
        "causality_claim": False,
    }


@app.get("/api/india/hindcast-results")
def hindcast_results():
    p = _csv(PREDICTIONS_PATH)
    return {"records": _json_records(p[p.model.isin([PRIMARY_MODEL] + BASELINES)]), "note": HINDCAST_NOTE}


@app.post("/api/india/hindcast")
def hindcast(request: HindcastRequest):
    p = _csv(PREDICTIONS_PATH)
    rows = p[(p.subsidiary == request.subsidiary) & (p.year == request.forecast_year)]
    samples = _csv(SAMPLES_PATH)
    lag = samples[(samples.subsidiary == request.subsidiary) & (samples.year == request.forecast_year)]
    if rows.empty or lag.empty:
        raise HTTPException(status_code=404, detail="No eligible outcome with prior-year exposure exists for this subsidiary and year.")
    by_model = rows.set_index("model").predicted
    lag = lag.iloc[0]
    expected = float(by_model[PRIMARY_MODEL])
    return {
        "subsidiary": request.subsidiary,
        "forecast_year": request.forecast_year,
        "hindcast": True,
        "observed_fatal_accidents": int(rows.actual.iloc[0]),
        "model_expected_count": round(expected, 2),
        "range_90pct": [int(poisson.ppf(0.05, expected)), int(poisson.ppf(0.95, expected))],
        "rolling_3yr_mean": round(float(by_model[BENCHMARK]), 2),
        "persistence_baseline": int(lag.lag1_fatal_accidents),
        "prior_year_manshifts_million": round(float(lag.exposure_lag1) / 1e6, 2),
        "trained_on_target_years": f"2011–{request.forecast_year - 1}",
        "explanation": {
            "method": "Poisson model with exposure offset: expected count = subsidiary rate (fitted on earlier years) × prior-year manshifts",
            "implied_rate_per_million_manshifts": round(expected / float(lag.exposure_lag1) * 1e6, 3),
            "interpretation": "The rate describes this subsidiary's past accidents per unit of work, not causes. Subsidiary-level, not mine-level.",
        },
        "warning": HINDCAST_NOTE,
    }


@app.post("/api/india/exposure-scenario")
def exposure_scenario(request: ScenarioRequest):
    rates, _ = _rates()
    r = rates.set_index("subsidiary").loc[request.subsidiary]
    m = request.manshifts_million
    expected = float(r.rate_per_million_manshifts) * m
    s = _csv(SAMPLES_PATH)
    return {
        "subsidiary": request.subsidiary,
        "manshifts_million": m,
        "rate_per_million_manshifts": round(float(r.rate_per_million_manshifts), 3),
        "expected_fatal_accidents": round(expected, 2),
        "rate_uncertainty_range": [round(float(r.ci95_low) * m, 2), round(float(r.ci95_high) * m, 2)],
        "year_to_year_range_90pct": [int(poisson.ppf(0.05, expected)), int(poisson.ppf(0.95, expected))],
        "historical_mean_annual_manshifts_million": round(float(s[s.subsidiary == request.subsidiary].exposure_lag1.mean()) / 1e6, 1),
        "interpretation": ("Scales this subsidiary's fatal-accident rate to the entered amount of work. It shows how "
                           "expected counts depend on exposure; it does not estimate the effect of any safety measure "
                           "and is not a forecast."),
    }


@app.post("/api/india/predict")
def predict(request: ForecastRequest):
    raise HTTPException(status_code=409, detail=(
        "Current-year forecasting from live data is not supported: verified outcomes end in "
        f"{_data_end_year()}. Use the Risk Outlook (/api/india/outlook) for a calibrated outlook from that data."))


@app.get("/api/india/causes")
def causes(subsidiary: str = Query("CIL", pattern="^(CIL|BCCL|CCL|ECL|MCL|NCL|NEC|SECL|WCL)$"),
           table: str = Query("fatal", pattern="^(fatal|serious)$")):
    """DGMS cause-wise accidents 2016–2022 (SANKET Statements X.5 / X.6), as printed."""
    c = _csv(CAUSES_PATH)
    c = c[(c.company == subsidiary) & (c.table == table)]
    persons = "persons_killed" if table == "fatal" else "persons_seriously_injured"
    cause = c[c.row_type == "cause"]
    totals = cause.groupby("label").agg(accidents=("accidents", "sum"), persons=(persons, "sum")).reset_index()
    all_acc = int(totals.accidents.sum())
    totals["share_pct"] = (100 * totals.accidents / all_acc).round(1) if all_acc else 0.0
    by_year = cause.pivot_table(index="reference_year", columns="label", values="accidents", aggfunc="sum").reset_index()
    places = c[c.row_type == "place"].groupby("label").accidents.sum().to_dict()
    return {
        "subsidiary": subsidiary, "table": table, "years": [2016, 2022],
        "total_accidents": all_acc,
        "persons_label": "persons killed" if table == "fatal" else "persons seriously injured",
        "causes": _json_records(totals.sort_values("accidents", ascending=False)),
        "by_year": _json_records(by_year.rename(columns={"reference_year": "year"})),
        "by_place": {k: int(v) for k, v in places.items()},
        "source": "DGMS SANKET 2016–2022, cause-wise statements X.5 (fatal) / X.6 (serious); 812/812 arithmetic checks pass",
        "interpretation": ("Causes are DGMS's classification from its enquiry into each accident. Counts are descriptive "
                           "(what happened), not a prediction. 'CIL' is the sum of the eight subsidiaries."),
    }


def _fatal_cause_counts() -> pd.DataFrame:
    """Fatal accidents by year, company and DGMS cause, 2016–2022 (SANKET X.5)."""
    c = _csv(CAUSES_PATH)
    return c[(c.table == "fatal") & (c.row_type == "cause")][["reference_year", "company", "label", "accidents"]]


@app.get("/api/india/future-causes")
def future_causes(target_year: int = Query(..., ge=2023, le=2026),
                  subsidiary: str = Query("CIL", pattern="^(CIL|BCCL|CCL|ECL|MCL|NCL|NEC|SECL|WCL)$")):
    """Expected fatal accidents in target_year split by DGMS cause: the outlook's expected count for each
    subsidiary times that subsidiary's 2016–2022 cause shares. CIL is the sum over predicted subsidiaries."""
    predicted = {r["subsidiary"]: r["expected_fatal_accidents"] for r in outlook(target_year)["subsidiaries"] if r["status"] == "ok"}
    counts = _fatal_cause_counts()
    past = counts[counts.company.isin(SUBSIDIARIES)].groupby(["company", "label"]).accidents.sum().unstack(fill_value=0)
    members = list(predicted) if subsidiary == "CIL" else [subsidiary]
    if subsidiary != "CIL" and subsidiary not in predicted:
        return {"target_year": target_year, "subsidiary": subsidiary, "status": "insufficient data", "causes": [],
                "note": f"{subsidiary} has too few verified recent years for a prediction, so its accidents are not split by cause."}
    expected = sum(predicted[s] * past.loc[s] / past.loc[s].sum() for s in members)
    past_total = past.loc[members].sum()
    rows = [{"label": label, "past_accidents_2016_2022": int(past_total[label]),
             "past_share_pct": round(100 * float(past_total[label]) / float(past_total.sum()), 1),
             "expected_fatal_accidents": round(float(mu), 2),
             "chance_at_least_one_pct": round(100 * float(1 - np.exp(-mu)), 0)}
            for label, mu in expected.items()]
    rows.sort(key=lambda r: -r["expected_fatal_accidents"])
    n_past = int(past_total.sum())
    return {
        "target_year": target_year, "subsidiary": subsidiary, "status": "ok",
        "subsidiaries_included": members,
        "expected_fatal_accidents": round(float(sum(predicted[s] for s in members)), 2),
        "past_accidents_used": n_past,
        "pattern_uncertain": n_past < FUTURE_CAUSE_MIN_ACCIDENTS,
        "causes": rows,
        "method": ("Expected fatal accidents (3-year average) × the share of each DGMS cause in the subsidiary's "
                   "fatal accidents of 2016–2022" + ("; CIL adds up the subsidiaries that have a prediction." if subsidiary == "CIL" else ".")),
        "caveats": [
            "Assumes each subsidiary's mix of causes stays as it was in 2016–2022.",
            "Chance of at least one accident uses the Poisson distribution and does not include uncertainty in the cause shares.",
            "Causes are DGMS's classification after enquiry. This shows where accidents are likely to come from, not why conditions change.",
        ] + ([f"Based on only {n_past} past fatal accidents, so the split is uncertain."] if n_past < FUTURE_CAUSE_MIN_ACCIDENTS else []),
    }


@app.get("/api/india/cause-trends")
def cause_trends():
    """CIL-wide fatal accidents by DGMS cause per year, and whether 2020–2022 differs clearly from 2016–2018.

    Two periods of equal length are compared with an exact conditional test for Poisson counts
    (binomial test of the later total out of both totals, p = 0.5)."""
    c = _fatal_cause_counts()
    c = c[c.company == "CIL"]
    by_year = c.pivot_table(index="reference_year", columns="label", values="accidents", aggfunc="sum").reset_index()
    rows = []
    for label, g in c.groupby("label"):
        early = int(g[g.reference_year.between(2016, 2018)].accidents.sum())
        late = int(g[g.reference_year.between(2020, 2022)].accidents.sum())
        p = float(binomtest(late, early + late, 0.5).pvalue) if early + late else 1.0
        direction = "no clear change" if p >= 0.05 else ("falling" if late < early else "rising")
        rows.append({"label": label, "avg_2016_2018": round(early / 3, 1), "avg_2020_2022": round(late / 3, 1),
                     "p_value": round(p, 3), "direction": direction})
    rows.sort(key=lambda r: -(r["avg_2016_2018"] + r["avg_2020_2022"]))
    return {
        "scope": "all CIL subsidiaries", "years": [2016, 2022],
        "by_year": _json_records(by_year.rename(columns={"reference_year": "year"})),
        "trends": rows,
        "method": ("Average fatal accidents per year in 2016–2018 vs 2020–2022; 'falling' or 'rising' only when an exact "
                   "Poisson comparison gives p < 0.05, otherwise 'no clear change'."),
        "caveat": "Seven years and small counts per cause: a 'no clear change' result may hide a real but small trend.",
    }


@app.get("/api/india/hypotheses")
def hypotheses():
    """Seven hypothesis tests on the verified data (ml/analysis/hypothesis_tests.py), as saved."""
    _require(HYPOTHESIS_DETAILS_PATH)
    results = json.loads(HYPOTHESIS_DETAILS_PATH.read_text())
    keep = ["id", "title", "statement", "test_short", "h0", "h1", "data", "n", "test", "test_reason", "statistic",
            "p_value", "p_holm", "decision", "supported", "effect", "meaning", "details"]
    return {
        "alpha": 0.05,
        "supported": sum(r["supported"] for r in results),
        "total": len(results),
        "hypotheses": [{k: r.get(k) for k in keep} for r in results],
        "method": ("Shapiro-Wilk decides between parametric and rank-based tests for paired data; counts use Poisson models or "
                   "exact tests; categories use chi-square. Holm's correction is applied across H1-H5 and H7; H6 is supported "
                   "when calibration is not rejected."),
        "caution": ("Confirmatory tests on existing data, written after the data and models were known. Associations are not "
                    "evidence of cause."),
        "source": "indian_coal_safety_data/hypothesis_tests_20261102",
    }


@app.get("/api/india/shap/global")
def shap_global():
    imp = _csv(SHAP_IMPORTANCE_PATH)
    manifest = json.loads(SHAP_MANIFEST_PATH.read_text()) if SHAP_MANIFEST_PATH.exists() else {}
    return {"importance": _json_records(imp), "model": manifest.get("model"), "explainer": manifest.get("explainer"),
            "test_years": manifest.get("test_years"), "n_explained": manifest.get("n_explained"),
            "max_additivity_error": manifest.get("max_additivity_error"),
            "relation_to_evaluated_model": manifest.get("relation_to_evaluated_model"), "caution": SHAP_CAUTION}


@app.get("/api/india/shap")
def shap_explanation(subsidiary: str = Query(..., pattern=SUB_PATTERN), year: int = Query(..., ge=2010, le=2023)):
    frame = _csv(SHAP_OUTLOOK_PATH) if year == 2023 else _csv(SHAP_ROLLING_PATH)
    row = frame[(frame.subsidiary_name == subsidiary) & (frame.year == year)]
    if row.empty:
        raise HTTPException(status_code=404, detail="No SHAP explanation: this subsidiary has no eligible outcome or previous-year values for that year.")
    r = row.iloc[0]
    labels = {"subsidiary": "Subsidiary (company identity)", "lag1_fatal_accidents": "Previous-year fatal accidents",
              "lag1_serious_accidents": "Previous-year serious accidents", "lag1_serious_injuries": "Previous-year serious injuries"}
    contribs = [{"feature": f, "label": labels[f], "contribution": round(float(r[f]), 3),
                 "value": subsidiary if f == "subsidiary" else (None if pd.isna(r.get(f"value_{f}")) else float(r[f"value_{f}"]))}
                for f in SHAP_FEATURES]
    return {
        "subsidiary": subsidiary, "year": year, "kind": "outlook (data ends 2022)" if year == 2023 else "hindcast",
        "base_value": round(float(r.base_value), 3),
        "prediction": round(float(r.predicted_clipped), 2),
        "actual": None if year == 2023 else int(r.actual),
        "contributions": sorted(contribs, key=lambda c: -abs(c["contribution"])),
        "trained_on_rows": int(r.n_train),
        "caution": SHAP_CAUTION,
    }


@app.get("/api/india/mine-records")
def mine_records(
    year: Optional[int] = None,
    state: Optional[str] = None,
    search: Optional[str] = None,
    limit: int = Query(100, ge=1, le=502),
    offset: int = Query(0, ge=0),
):
    frame = _csv(MINE_PATH)
    if year is not None:
        frame = frame[frame.year == year]
    if state:
        frame = frame[frame.state.astype(str).str.contains(state, case=False, na=False)]
    if search:
        frame = frame[frame.mine_name.astype(str).str.contains(search, case=False, na=False)]
    return {"total": int(len(frame)), "offset": offset, "limit": limit,
            "records": _json_records(frame.iloc[offset:offset + limit])}


@app.get("/api/india/source-info")
def source_info():
    som = _csv(SOM_MANIFEST_PATH)
    sanket = _csv(SANKET_MANIFEST_PATH)
    return {
        "sources": [
            {"name": "Fatal-accident target table v3", "path": str(TARGET_PATH.relative_to(ROOT)),
             "years_used": "1999–2022; at least 7 of 8 subsidiaries every year 2006–2022", "level": "CIL subsidiary-year",
             "use": "Outcome for all analysis, the hindcast and the outlook"},
            {"name": "DGMS Statistics of Mines in India, Vol. I (Coal)", "editions": _json_records(som[["reference_year", "source_url", "sha256"]]),
             "level": "owner (CIL subsidiary)-year", "use": "Fatal-accident values 2010–2015 (Amendment A1); manshift exposure"},
            {"name": "DGMS SANKET 2016–2022 (2024)", "editions": _json_records(sanket[["source_url", "sha256"]]),
             "level": "company-year", "use": "Fatal-accident values 2016–2022 (Amendment A2)"},
            {"name": "Source-selection policy incl. Amendments A1 and A2",
             "path": "indian_coal_safety_data/model_readiness_review_20261027/source_selection_policy.md",
             "use": "Rules deciding which source value is eligible"},
            {"name": "Row-level source decision ledger",
             "path": "indian_coal_safety_data/indian_only_data_inventory_v1_20261027/data/target_views/row_level_source_decision_evidence_1999_2025.csv",
             "use": "Provenance of every DGMS / Ministry of Coal edition; conflicts preserved"},
            {"name": "Lok Sabha Question 181 annexure", "url": "https://sansad.in/getFile/loksabhaquestions/annex/184/AS181_n2jyM1.pdf?source=pqals",
             "years_used": "2020–2024", "level": "accident-listed mine/state/year", "use": "Descriptive mine explorer only"},
        ],
        "foreign_mining_data_used_by_this_app": False,
    }
