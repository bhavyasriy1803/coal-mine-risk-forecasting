"""Rolling-origin (expanding-window) hindcast evaluation for Indian subsidiary panels.

For each test year Y, models are fitted only on target years < Y, then scored
on Y. This is a retrospective hindcast, not a forecast: lag features are the
published prior-year counts, and whether each value was published before Y
began has not been verified.

Compares against simple baselines (persistence, rolling means, expanding
subsidiary mean) and reports a year-clustered bootstrap interval for the MAE
difference against persistence.

Writes only to a new dated folder; never modifies earlier outputs.
Run: venv/bin/python -m ml.evaluation.rolling_origin
"""
from __future__ import annotations

import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import PoissonRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from ml.india_policy_target_pipeline import load_target, make_exact_lag_samples

ROOT = Path(__file__).resolve().parents[2]
INDIA = ROOT / "indian_coal_safety_data"
ENHANCED_PANEL = INDIA / "enhanced_model_output/enhanced_panel.csv"
OUT = INDIA / "evaluation_audit_20261028"
SEED = 42
N_BOOT = 2000


def _pipe(numeric: list[str], estimator) -> Pipeline:
    return Pipeline([
        ("feat", ColumnTransformer([
            ("sub", OneHotEncoder(handle_unknown="ignore", drop="first"), ["subsidiary"]),
            ("num", StandardScaler(), numeric)])),
        ("model", estimator)])


def _history_mean(history: pd.DataFrame, sub: str, year: int, window: int | None) -> float:
    """Mean of observed target values for `sub` before `year` (gaps stay gaps)."""
    h = history[(history.subsidiary == sub) & (history.year < year)]
    if window is not None:
        h = h[h.year >= year - window]
    return float(h.fatal_accidents.mean()) if len(h) else np.nan


def enhanced_samples() -> tuple[pd.DataFrame, pd.DataFrame, list[str]]:
    """Samples from the superseded 200-row panel, built as in india_enhanced_pipeline."""
    panel = pd.read_csv(ENHANCED_PANEL)
    prev = panel.assign(year=panel.year + 1)[
        ["year", "subsidiary", "fatal_accidents", "serious_accidents", "serious_injuries"]]
    prev.columns = ["year", "subsidiary", "lag1_fatal_accidents", "lag1_serious_accidents", "lag1_serious_injuries"]
    s = panel[["year", "subsidiary", "fatal_accidents"]].merge(prev, on=["year", "subsidiary"])
    s["year_trend"] = (s.year - 1999) / (2023 - 1999)
    numeric = ["lag1_fatal_accidents", "lag1_serious_accidents", "lag1_serious_injuries", "year_trend"]
    return s.dropna(subset=numeric), panel[["year", "subsidiary", "fatal_accidents"]], numeric


def policy_samples() -> tuple[pd.DataFrame, pd.DataFrame, list[str]]:
    """Exact-adjacent-year samples from the 110-row policy-eligible target."""
    target = load_target()
    s = make_exact_lag_samples(target).rename(columns={"target_year": "year"})
    history = target.rename(columns={"reporting_year": "year", "entity_name": "subsidiary"})
    return s, history[["year", "subsidiary", "fatal_accidents"]], ["lag1_fatal_accidents"]


def rolling_origin(samples: pd.DataFrame, history: pd.DataFrame, numeric: list[str],
                   first_test_year: int, min_train: int = 30) -> pd.DataFrame:
    models = {
        "Poisson GLM": lambda: _pipe(numeric, PoissonRegressor(alpha=1.0, max_iter=2000)),
        "Gradient Boosting": lambda: _pipe(numeric, GradientBoostingRegressor(
            n_estimators=100, max_depth=3, learning_rate=0.1, min_samples_leaf=5, random_state=SEED)),
    }
    cols = ["subsidiary"] + numeric
    rows = []
    for year in sorted(samples.year.unique()):
        train, test = samples[samples.year < year], samples[samples.year == year]
        if year < first_test_year or len(train) < min_train or test.empty:
            continue
        preds = {"Persistence (prior year)": test.lag1_fatal_accidents.to_numpy(float)}
        for name, window in [("Rolling 3-year mean", 3), ("Rolling 5-year mean", 5), ("Expanding subsidiary mean", None)]:
            preds[name] = np.array([_history_mean(history, r.subsidiary, year, window) for r in test.itertuples()])
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            for name, make in models.items():
                preds[name] = np.clip(make().fit(train[cols], train.fatal_accidents).predict(test[cols]), 0, None)
        for name, p in preds.items():
            for r, value in zip(test.itertuples(), p):
                rows.append({"year": int(year), "subsidiary": r.subsidiary, "n_train": len(train),
                             "model": name, "actual": int(r.fatal_accidents), "predicted": float(value)})
    return pd.DataFrame(rows)


def summarise(preds: pd.DataFrame) -> pd.DataFrame:
    """MAE per model, plus a year-clustered bootstrap CI for (model MAE - persistence MAE)."""
    p = preds.dropna(subset=["predicted"]).assign(abs_err=lambda d: (d.actual - d.predicted).abs())
    wide = p.pivot_table(index=["year", "subsidiary"], columns="model", values="abs_err").dropna()
    years = wide.index.get_level_values("year").unique().to_numpy()
    by_year = {y: wide.xs(y, level="year") for y in years}
    rng = np.random.default_rng(SEED)
    base = "Persistence (prior year)"
    boot = {m: [] for m in wide.columns}
    for _ in range(N_BOOT):
        sample = pd.concat([by_year[y] for y in rng.choice(years, size=len(years), replace=True)])
        for m in wide.columns:
            boot[m].append(sample[m].mean() - sample[base].mean())
    out = []
    for m in wide.columns:
        lo, hi = np.percentile(boot[m], [2.5, 97.5])
        out.append({"model": m, "n_test": len(wide), "test_years": f"{years.min()}-{years.max()}",
                    "mae": round(wide[m].mean(), 3),
                    "mae_minus_persistence": round(wide[m].mean() - wide[base].mean(), 3),
                    "ci95_low": round(lo, 3), "ci95_high": round(hi, 3)})
    return pd.DataFrame(out).sort_values("mae").reset_index(drop=True)


def run() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    experiments = {
        # Superseded panel: includes 90 policy-excluded rows; reported for comparison only.
        "enhanced_200_row_panel": (*enhanced_samples(), 2010),
        # Policy-eligible target: the only source-policy-compliant outcome set.
        "policy_eligible_110_row_target": (*policy_samples(), 2005),
    }
    manifest = {"method": "rolling-origin expanding-window hindcast; retrospective, not a forecast",
                "point_in_time_availability_verified": False, "bootstrap": f"{N_BOOT} year-clustered resamples",
                "foreign_data_used": False, "experiments": {}}
    for name, (samples, history, numeric, first_year) in experiments.items():
        preds = rolling_origin(samples, history, numeric, first_year)
        summary = summarise(preds)
        preds.to_csv(OUT / f"{name}_predictions.csv", index=False)
        summary.to_csv(OUT / f"{name}_summary.csv", index=False)
        manifest["experiments"][name] = {"features": ["subsidiary"] + numeric,
                                         "test_rows_by_year": preds[preds.model == "Persistence (prior year)"]
                                         .groupby("year").size().to_dict(),
                                         "summary": summary.to_dict("records")}
        print(f"\n== {name} ==\n{summary.to_string(index=False)}")
    (OUT / "rolling_origin_manifest.json").write_text(json.dumps(manifest, indent=2, default=int))
    return manifest


if __name__ == "__main__":
    run()
