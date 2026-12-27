"""Exposure-offset count models for subsidiary-year fatal accidents (target v2).

Retrospective hindcast. For target year t every predictor comes from year t-1
or earlier, including the exposure: E = manshifts worked in t-1 (DGMS Statistics
of Mines Vol. I). Using t-1 exposure keeps the offset available before t begins;
the publication date of each SOM edition is still unverified, so this is a
hindcast, not a forecast.

A Poisson GLM with offset log(E) is fitted as PoissonRegressor on the rate y/E'
with sample_weight=E', where E' = E / mean(E_train). This has the same score
equations as the offset model, and the weighted loss sklearn minimises equals the
mean count deviance, so the fixed penalty acts on the intended scale. (Using raw
manshifts makes the rate deviance ~1e-7 of the count deviance and the penalty
shrinks every model to the pooled rate.) All model settings are fixed here
before evaluation; nothing is tuned on test years.

Run: venv/bin/python -m ml.evaluation.exposure_models
"""
from __future__ import annotations

import json
from pathlib import Path
import warnings

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import PoissonRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from ml.data_integrity import INDIA
from ml.evaluation.rolling_origin import N_BOOT, SEED, summarise

V2 = INDIA / "fatal_accident_target_table_v2_20261028"
SOM = INDIA / "dgms_statistics_of_mines_vol1_20261028/som_vol1_subsidiary_year_candidate_2010_2015.csv"
OUT = INDIA / "evaluation_exposure_models_20261028"
FIRST_TEST_YEAR = 2013  # first year with two earlier target years carrying lagged exposure
ALPHA = 1.0             # fixed a priori; ridge penalty on standardised covariates
PER = 1e6               # rates expressed per million manshifts


def load_history(target_dir: Path = V2, views_file: str = "other_outcome_views_v2.csv") -> pd.DataFrame:
    """One row per subsidiary-year: eligible outcomes (target v2 by default) and SOM exposure/covariates."""
    fa = pd.read_csv(target_dir / "fatal_accident_target_table.csv")[["reporting_year", "entity_name", "fatal_accidents"]]
    fa.columns = ["year", "subsidiary", "fatal_accidents"]
    views = pd.read_csv(target_dir / views_file)
    sa = views[(views.measure == "serious_accidents") & views.status.str.startswith("eligible")]
    sa = sa[["year", "subsidiary", "value"]].rename(columns={"value": "serious_accidents"})
    som = pd.read_csv(SOM)
    som["bg_share"] = som.manshifts_belowground.fillna(0) / som.manshifts_total  # NCL prints "--": no BG workings
    gassy23 = som[["gassy_deg_II_only", "gassy_deg_III_only", "gassy_deg_I_and_II", "gassy_deg_I_and_III",
                   "gassy_deg_II_and_III", "gassy_deg_I_II_III"]].fillna(0).sum(axis=1)
    # Degree II/III gassy BG mines per 100 mines; NCL (no BG mines) = 0; 2015 not published owner-wise -> NaN
    som["gassy_II_III_per_100_mines"] = np.where(som.gassy_status == "statement_not_published_ownerwise", np.nan,
                                                 100 * gassy23 / som.no_of_mines)
    som = som[["year", "subsidiary", "manshifts_total", "bg_share", "gassy_II_III_per_100_mines"]]
    keys = pd.concat([fa[["year", "subsidiary"]], som[["year", "subsidiary"]]]).drop_duplicates()
    return keys.merge(fa, how="left").merge(sa, how="left").merge(som, how="left").sort_values(["year", "subsidiary"])


def make_samples(history: pd.DataFrame) -> pd.DataFrame:
    """Target year t joined to year t-1 predictors; rows lacking target, exposure or lag outcome are dropped."""
    prev = history.assign(year=history.year + 1).rename(columns={
        "fatal_accidents": "lag1_fatal_accidents", "serious_accidents": "lag1_serious_accidents",
        "manshifts_total": "exposure_lag1", "bg_share": "lag1_bg_share",
        "gassy_II_III_per_100_mines": "lag1_gassy_II_III_per_100_mines"})
    s = history[["year", "subsidiary", "fatal_accidents"]].merge(prev, on=["year", "subsidiary"])
    s = s.dropna(subset=["fatal_accidents", "exposure_lag1", "lag1_fatal_accidents"])
    s["lag1_fa_rate"] = s.lag1_fatal_accidents / s.exposure_lag1 * PER
    s["lag1_sa_rate"] = s.lag1_serious_accidents / s.exposure_lag1 * PER
    return s.reset_index(drop=True)


def _rate_history(history: pd.DataFrame, sub: str, year: int, window: int) -> float:
    """Pooled fatal-accident rate over the subsidiary's eligible years in [year-window, year-1]."""
    h = history[(history.subsidiary == sub) & history.year.between(year - window, year - 1)]
    h = h.dropna(subset=["fatal_accidents", "manshifts_total"])
    return h.fatal_accidents.sum() / h.manshifts_total.sum() if len(h) else np.nan


def _count_mean(history: pd.DataFrame, sub: str, year: int, window: int) -> float:
    h = history[(history.subsidiary == sub) & history.year.between(year - window, year - 1)].fatal_accidents.dropna()
    return float(h.mean()) if len(h) else np.nan


class OffsetGLM:
    """Poisson GLM with log(exposure) offset, via rate target and exposure weights (see module docstring)."""

    def __init__(self, pipeline: Pipeline):
        self.pipeline = pipeline

    def fit(self, X, counts, exposure) -> "OffsetGLM":
        self.scale = float(np.mean(exposure))
        e = np.asarray(exposure, dtype=float) / self.scale
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.pipeline.fit(X, np.asarray(counts, dtype=float) / e, model__sample_weight=e)
        return self

    def predict(self, X, exposure) -> np.ndarray:
        return self.pipeline.predict(X) * np.asarray(exposure, dtype=float) / self.scale


def glm(numeric: list[str], fixed_effects: bool, alpha: float | None = None) -> Pipeline:
    alpha = ALPHA if alpha is None else alpha  # read at call time so sensitivity runs can vary it
    parts = [("num", StandardScaler(), numeric)] if numeric else []
    if fixed_effects:
        parts.append(("sub", OneHotEncoder(handle_unknown="ignore"), ["subsidiary"]))
    if not parts:  # intercept-only pooled rate
        return Pipeline([("model", PoissonRegressor(alpha=0.0, max_iter=1000))])
    return Pipeline([("feat", ColumnTransformer(parts)), ("model", PoissonRegressor(alpha=alpha, max_iter=3000))])


MODELS = {
    "GLM offset: pooled rate": ([], False),
    "GLM offset: subsidiary effects": ([], True),
    "GLM offset: subsidiary + lag FA rate + lag SA rate": (["lag1_fa_rate", "lag1_sa_rate"], True),
    "GLM offset: lag FA rate + lag SA rate + BG share": (["lag1_fa_rate", "lag1_sa_rate", "lag1_bg_share"], False),
}


def _fit_predict(name: str, train: pd.DataFrame, test: pd.DataFrame) -> np.ndarray:
    numeric, fe = MODELS[name]
    cols = numeric + (["subsidiary"] if fe else [])
    tr = train.dropna(subset=numeric)
    X_tr = tr[cols] if cols else np.zeros((len(tr), 1))
    X_te = test[cols] if cols else np.zeros((len(test), 1))
    model = OffsetGLM(glm(numeric, fe)).fit(X_tr, tr.fatal_accidents, tr.exposure_lag1)
    out = np.full(len(test), np.nan)
    ok = test[numeric].notna().all(axis=1).to_numpy() if numeric else np.ones(len(test), bool)
    out[ok] = model.predict(X_te[ok], test.exposure_lag1.to_numpy()[ok])
    return out


def rolling_origin(history: pd.DataFrame, samples: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for year in sorted(y for y in samples.year.unique() if y >= FIRST_TEST_YEAR):
        train, test = samples[samples.year < year], samples[samples.year == year]
        preds = {
            "Persistence (prior year)": test.lag1_fatal_accidents.to_numpy(float),
            "Rolling 3-year mean": np.array([_count_mean(history, r.subsidiary, year, 3) for r in test.itertuples()]),
            "Rolling 5-year mean": np.array([_count_mean(history, r.subsidiary, year, 5) for r in test.itertuples()]),
            "Exposure-scaled 3-year rate": np.array(
                [_rate_history(history, r.subsidiary, year, 3) * r.exposure_lag1 for r in test.itertuples()]),
        }
        for name in MODELS:
            preds[name] = _fit_predict(name, train, test)
        for name, p in preds.items():
            for r, v in zip(test.itertuples(), p):
                rows.append({"year": int(year), "subsidiary": r.subsidiary, "n_train": len(train), "model": name,
                             "actual": int(r.fatal_accidents), "predicted": float(v)})
    return pd.DataFrame(rows)


def dispersion(samples: pd.DataFrame) -> dict:
    """Pearson chi2/df of the unpenalised subsidiary-effects offset GLM on all samples (descriptive)."""
    m = OffsetGLM(glm([], True, alpha=0.0)).fit(samples[["subsidiary"]], samples.fatal_accidents, samples.exposure_lag1)
    mu = m.predict(samples[["subsidiary"]], samples.exposure_lag1)
    pearson = float((((samples.fatal_accidents - mu) ** 2) / mu).sum())
    df = len(samples) - samples.subsidiary.nunique()
    return {"n": len(samples), "parameters": int(samples.subsidiary.nunique()), "pearson_chi2": round(pearson, 2),
            "df": int(df), "dispersion": round(pearson / df, 3)}


def run() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    history = load_history()
    samples = make_samples(history)
    preds = rolling_origin(history, samples)
    summary = summarise(preds)
    disp = dispersion(samples)
    samples.to_csv(OUT / "modelling_samples.csv", index=False)
    preds.to_csv(OUT / "rolling_origin_predictions.csv", index=False)
    summary.to_csv(OUT / "rolling_origin_summary.csv", index=False)
    manifest = {"target": "v2 fatal accidents, CIL subsidiary-year", "exposure": "manshifts worked in t-1 (DGMS SOM)",
                "predictors_all_lagged": True, "point_in_time_availability_verified": False,
                "alpha_fixed_a_priori": ALPHA, "first_test_year": FIRST_TEST_YEAR, "bootstrap": f"{N_BOOT} year-clustered",
                "seed": SEED, "samples_by_year": samples.groupby("year").size().to_dict(),
                "dispersion": disp, "summary": summary.to_dict("records")}
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2, default=int))
    print("Samples by target year:", manifest["samples_by_year"])
    print("Dispersion (subsidiary-effects offset GLM, all samples):", disp)
    print(summary[["model", "n_test", "test_years", "mae", "mae_minus_persistence", "ci95_low", "ci95_high"]].to_string(index=False))
    return manifest


if __name__ == "__main__":
    run()
