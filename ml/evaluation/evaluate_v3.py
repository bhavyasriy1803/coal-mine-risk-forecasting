"""Rolling-origin hindcast evaluation on fatal-accident target v3.

Design fixed before running (2026-10-28); nothing is tuned on test years:
  A  count models without exposure (lag fatal accidents), primary test window
     2010-2022, secondary 2005-2022; the same window on target v2 for comparison
  B  as A plus lagged serious accidents and serious injuries (v3 outcome views)
  C  the exposure-offset GLMs of ml/evaluation/exposure_models.py on v3
     (exposure exists only for 2010-2015, so targets 2011-2016)

Models, penalties and seeds are those of rolling_origin.py and exposure_models.py.
Retrospective hindcast: SANKET (2024) and the SOM volumes post-date most targets.
Writes only to indian_coal_safety_data/evaluation_v3_20261028/.
Run: venv/bin/python -m ml.evaluation.evaluate_v3
"""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

import ml.evaluation.exposure_models as em
from ml.build_target_v2 import OUT as V2_DIR
from ml.build_target_v3 import OUT as V3_DIR
from ml.data_integrity import INDIA
from ml.evaluation.rolling_origin import N_BOOT, SEED, rolling_origin, summarise
from ml.india_policy_target_pipeline import make_exact_lag_samples

OUT = INDIA / "evaluation_v3_20261028"
PRIMARY_FIRST, SECONDARY_FIRST = 2010, 2005
BENCHMARK = "Rolling 3-year mean"


def _target(directory) -> pd.DataFrame:
    t = pd.read_csv(directory / "fatal_accident_target_table.csv")
    return t.drop(columns=[c for c in ("admitted_by", "superseded_value") if c in t.columns])


def samples_and_history(directory, views_file: str | None = None) -> tuple[pd.DataFrame, pd.DataFrame]:
    t = _target(directory)
    s = make_exact_lag_samples(t).rename(columns={"target_year": "year"})
    if views_file:
        v = pd.read_csv(directory / views_file)
        v = v[v.status.str.startswith("eligible")]
        for m in ("serious_accidents", "serious_injuries"):
            lag = v[v.measure == m][["year", "subsidiary", "value"]].assign(year=lambda d: d.year + 1)
            s = s.merge(lag.rename(columns={"value": f"lag1_{m}"}), on=["year", "subsidiary"], how="left")
    history = t.rename(columns={"reporting_year": "year", "entity_name": "subsidiary"})[["year", "subsidiary", "fatal_accidents"]]
    return s, history


def pairwise(preds: pd.DataFrame, a: str, b: str) -> dict:
    """Year-clustered bootstrap CI of MAE(a) - MAE(b) on rows common to both."""
    p = preds.dropna(subset=["predicted"]).assign(ae=lambda d: (d.actual - d.predicted).abs())
    w = p[p.model.isin([a, b])].pivot_table(index=["year", "subsidiary"], columns="model", values="ae").dropna()
    years = w.index.get_level_values("year").unique().to_numpy()
    by_year = {y: w.xs(y, level="year") for y in years}
    rng = np.random.default_rng(SEED)
    diffs = []
    for _ in range(N_BOOT):
        s = pd.concat([by_year[y] for y in rng.choice(years, size=len(years), replace=True)])
        diffs.append(s[a].mean() - s[b].mean())
    lo, hi = np.percentile(diffs, [2.5, 97.5])
    return {"model": a, "versus": b, "n": len(w), "mae_difference": round(w[a].mean() - w[b].mean(), 3),
            "ci95_low": round(lo, 3), "ci95_high": round(hi, 3)}


def full_metrics(preds: pd.DataFrame) -> pd.DataFrame:
    """MAE, RMSE, mean Poisson deviance and bias per model, on the rows common to all models."""
    from sklearn.metrics import mean_absolute_error, mean_poisson_deviance, mean_squared_error
    p = preds.dropna(subset=["predicted"])
    keys = p.pivot_table(index=["year", "subsidiary"], columns="model", values="predicted").dropna().index
    p = p.set_index(["year", "subsidiary"]).loc[keys].reset_index()
    rows = []
    for m, g in p.groupby("model"):
        y, f = g.actual.to_numpy(float), g.predicted.to_numpy(float)
        rows.append({"model": m, "n_test": len(g), "mae": round(mean_absolute_error(y, f), 3),
                     "rmse": round(float(np.sqrt(mean_squared_error(y, f))), 3),
                     "poisson_deviance": round(mean_poisson_deviance(y, np.clip(f, 1e-6, None)), 3),
                     "bias_mean_predicted_minus_actual": round(float((f - y).mean()), 3)})
    return pd.DataFrame(rows).sort_values("mae").reset_index(drop=True)


def horizon_errors(history: pd.DataFrame, max_horizon: int = 4, first: int = PRIMARY_FIRST, last: int = 2022) -> pd.DataFrame:
    """MAE of a 3-year average made k years before the target (needs >= 2 eligible values in its window)."""
    rows = []
    for k in range(1, max_horizon + 1):
        errs = []
        for y in range(first, last + 1):
            for sub in history.subsidiary.unique():
                past = history[(history.subsidiary == sub) & history.year.between(y - k - 2, y - k)].fatal_accidents
                act = history[(history.subsidiary == sub) & (history.year == y)].fatal_accidents
                if len(past) >= 2 and len(act):
                    errs.append(abs(act.iloc[0] - past.mean()))
        rows.append({"horizon_years": k, "mae": round(float(np.mean(errs)), 3), "n": len(errs)})
    return pd.DataFrame(rows)


def interval_calibration(preds: pd.DataFrame, model: str = BENCHMARK) -> pd.DataFrame:
    """Share of outcomes inside Poisson central intervals around a model's expected count."""
    from scipy.stats import poisson
    r = preds[preds.model == model].dropna(subset=["predicted"])
    out = []
    for q in (0.8, 0.9):
        lo, hi = poisson.ppf((1 - q) / 2, r.predicted), poisson.ppf(1 - (1 - q) / 2, r.predicted)
        out.append({"model": model, "nominal": q, "actual_coverage": round(float(((r.actual >= lo) & (r.actual <= hi)).mean()), 3),
                    "n": len(r)})
    return pd.DataFrame(out)


def run() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    results, pairs, manifest = {}, [], {"design_fixed_before_run": True, "bootstrap": f"{N_BOOT} year-clustered",
                                        "seed": SEED, "point_in_time_availability_verified": False, "experiments": {}}
    s3, h3 = samples_and_history(V3_DIR)
    s2, h2 = samples_and_history(V2_DIR)
    s3x, _ = samples_and_history(V3_DIR, "other_outcome_views_v3.csv")
    s3x = s3x.dropna(subset=["lag1_serious_accidents", "lag1_serious_injuries"])
    experiments = {
        "A_v3_lagFA_2010_2022": (s3, h3, ["lag1_fatal_accidents"], PRIMARY_FIRST),
        "A_v3_lagFA_2005_2022": (s3, h3, ["lag1_fatal_accidents"], SECONDARY_FIRST),
        "A_v2_lagFA_2010_on": (s2, h2, ["lag1_fatal_accidents"], PRIMARY_FIRST),
        "B_v3_lagFA_SA_SI_2010_2022": (s3x, h3, ["lag1_fatal_accidents", "lag1_serious_accidents", "lag1_serious_injuries"], PRIMARY_FIRST),
    }
    for name, (s, h, numeric, first) in experiments.items():
        preds = rolling_origin(s, h, numeric, first)
        summary = summarise(preds)
        preds.to_csv(OUT / f"{name}_predictions.csv", index=False)
        summary.to_csv(OUT / f"{name}_summary.csv", index=False)
        full_metrics(preds).to_csv(OUT / f"{name}_metrics.csv", index=False)
        results[name] = summary
        for m in ("Gradient Boosting", "Poisson GLM"):
            pairs.append({"experiment": name, **pairwise(preds, m, BENCHMARK)})
        per_year = preds.assign(ae=lambda d: (d.actual - d.predicted).abs()).pivot_table(
            index="year", columns="model", values="ae", aggfunc="mean")
        per_year.round(3).to_csv(OUT / f"{name}_mae_by_year.csv")
        manifest["experiments"][name] = {"features": ["subsidiary"] + numeric, "first_test_year": first,
                                         "test_rows_by_year": preds[preds.model == "Persistence (prior year)"].groupby("year").size().to_dict(),
                                         "summary": summary.to_dict("records")}

    horizon_errors(h3).to_csv(OUT / "outlook_horizon_errors.csv", index=False)
    interval_calibration(pd.read_csv(OUT / "A_v3_lagFA_2010_2022_predictions.csv")).to_csv(
        OUT / "outlook_interval_calibration.csv", index=False)

    hist = em.load_history(V3_DIR, "other_outcome_views_v3.csv")
    samp = em.make_samples(hist)
    samp.to_csv(OUT / "C_v3_modelling_samples.csv", index=False)
    epreds = em.rolling_origin(hist, samp)
    esum = summarise(epreds)
    epreds.to_csv(OUT / "C_v3_exposure_predictions.csv", index=False)
    esum.to_csv(OUT / "C_v3_exposure_summary.csv", index=False)
    full_metrics(epreds).to_csv(OUT / "C_v3_exposure_metrics.csv", index=False)
    results["C_v3_exposure_2013_2016"] = esum
    for m in ("GLM offset: subsidiary effects", "GLM offset: subsidiary + lag FA rate + lag SA rate"):
        pairs.append({"experiment": "C_v3_exposure_2013_2016", **pairwise(epreds, m, BENCHMARK)})
    manifest["experiments"]["C_v3_exposure_2013_2016"] = {
        "samples_by_year": samp.groupby("year").size().to_dict(), "dispersion": em.dispersion(samp),
        "summary": esum.to_dict("records")}

    pd.DataFrame(pairs).to_csv(OUT / "pairwise_vs_rolling_3yr.csv", index=False)
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, default=int))
    for name, summary in results.items():
        print(f"\n== {name}\n" + summary[["model", "n_test", "test_years", "mae", "mae_minus_persistence",
                                           "ci95_low", "ci95_high"]].to_string(index=False))
    print("\n== Pairwise vs rolling 3-year mean\n" + pd.DataFrame(pairs).to_string(index=False))
    return manifest


if __name__ == "__main__":
    run()
