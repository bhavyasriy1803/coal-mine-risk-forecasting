"""SHAP explanations for the Gradient Boosting model on target v3 (experiment B of evaluate_v3).

The model has the specification evaluated in ml/evaluation/evaluate_v3.py experiment B
(subsidiary + previous-year fatal accidents, serious accidents and serious injuries;
same estimator settings and seed) but feeds the three counts to the trees as raw
values instead of standardised ones. Trees do not need scaling, and with scaled
inputs four test rows sat exactly on split thresholds, where sklearn and SHAP round
differently and SHAP's additivity check failed. The raw-input model gives the same
prediction on 95 of 99 test rows; the other four differ by up to 1.42 (overall MAE
2.302 vs 2.296). Those rows are recorded in the manifest and pinned by tests.

SHAP values are computed inside the rolling origin: for each test year the model is
fitted on earlier years only and explained with shap.TreeExplainer (interventional),
using all of that year's training rows as the background. The subsidiary's
contribution is the sum over its one-hot columns.

SHAP describes how the MODEL arrives at a prediction. It is not evidence that a
factor causes accidents, and this model is not more accurate than a 3-year average.

Also explains a 2023 prediction from a model fitted on all target years up to 2022.
Writes to indian_coal_safety_data/explainability_shap_20261028/.
Run: venv/bin/python -m ml.explainability.shap_v3
"""
from __future__ import annotations

import json
import warnings

import numpy as np
import pandas as pd
import shap
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from ml.build_target_v3 import OUT as V3_DIR
from ml.data_integrity import INDIA
from ml.evaluation.evaluate_v3 import OUT as EVAL_DIR, PRIMARY_FIRST, samples_and_history
from ml.evaluation.rolling_origin import SEED

OUT = INDIA / "explainability_shap_20261028"
NUMERIC = ["lag1_fatal_accidents", "lag1_serious_accidents", "lag1_serious_injuries"]
FEATURE_LABELS = {"lag1_fatal_accidents": "Previous-year fatal accidents",
                  "lag1_serious_accidents": "Previous-year serious accidents",
                  "lag1_serious_injuries": "Previous-year serious injuries",
                  "subsidiary": "Subsidiary (company identity)"}


def make_model() -> Pipeline:
    """Experiment B's Gradient Boosting, with raw (unscaled) counts for the trees."""
    return Pipeline([
        ("feat", ColumnTransformer([
            ("sub", OneHotEncoder(handle_unknown="ignore", drop="first"), ["subsidiary"]),
            ("num", "passthrough", NUMERIC)])),
        ("model", GradientBoostingRegressor(n_estimators=100, max_depth=3, learning_rate=0.1,
                                            min_samples_leaf=5, random_state=SEED))])


def explain(model, background: pd.DataFrame, rows: pd.DataFrame) -> pd.DataFrame:
    """Grouped SHAP values (output units: fatal accidents) for `rows`."""
    feat, gbr = model.named_steps["feat"], model.named_steps["model"]
    names = list(feat.get_feature_names_out())
    bg, x = (np.asarray(feat.transform(d[["subsidiary"] + NUMERIC]), dtype=float) for d in (background, rows))
    masker = shap.maskers.Independent(bg, max_samples=len(bg))  # every training row, no random subsample
    explainer = shap.TreeExplainer(gbr, data=masker, feature_perturbation="interventional")
    values = explainer.shap_values(x, check_additivity=True)
    out = pd.DataFrame({"base_value": float(np.ravel(explainer.expected_value)[0]),
                        "model_output": gbr.predict(x)}, index=rows.index)
    for f in NUMERIC:
        out[f] = values[:, names.index(f"num__{f}")]
    out["subsidiary"] = values[:, [i for i, n in enumerate(names) if n.startswith("sub__")]].sum(axis=1)
    return out


def rolling_shap(samples: pd.DataFrame) -> pd.DataFrame:
    frames = []
    for year in sorted(y for y in samples.year.unique() if y >= PRIMARY_FIRST):
        train, test = samples[samples.year < year], samples[samples.year == year]
        if len(train) < 30 or test.empty:
            continue
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            model = make_model().fit(train[["subsidiary"] + NUMERIC], train.fatal_accidents)
        e = explain(model, train, test)
        e.insert(0, "subsidiary_name", test.subsidiary.values)
        e.insert(0, "year", year)
        e.insert(2, "actual", test.fatal_accidents.values)
        for f in NUMERIC:
            e[f"value_{f}"] = test[f].values
        e["n_train"] = len(train)
        e["predicted_clipped"] = e.model_output.clip(lower=0)
        frames.append(e)
    return pd.concat(frames, ignore_index=True)


def outlook_shap(samples: pd.DataFrame, history: pd.DataFrame, views: pd.DataFrame) -> pd.DataFrame:
    """Explain a 2023 prediction from previous-year (2022) values, model fitted on targets up to 2022."""
    end = int(history.year.max())
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        model = make_model().fit(samples[["subsidiary"] + NUMERIC], samples.fatal_accidents)
    last = history[history.year == end][["subsidiary", "fatal_accidents"]].rename(columns={"fatal_accidents": "lag1_fatal_accidents"})
    v = views[views.status.str.startswith("eligible") & (views.year == end)]
    for m in ("serious_accidents", "serious_injuries"):
        last = last.merge(v[v.measure == m][["subsidiary", "value"]].rename(columns={"value": f"lag1_{m}"}), on="subsidiary", how="left")
    last = last.dropna(subset=NUMERIC).reset_index(drop=True)
    e = explain(model, samples, last)
    e.insert(0, "subsidiary_name", last.subsidiary.values)
    e.insert(0, "year", end + 1)
    for f in NUMERIC:
        e[f"value_{f}"] = last[f].values
    e["predicted_clipped"] = e.model_output.clip(lower=0)
    e["n_train"] = len(samples)
    return e


def compare_with_evaluation(roll: pd.DataFrame) -> pd.DataFrame:
    """Raw-input predictions vs the evaluated (scaled-input) Gradient Boosting predictions."""
    b = pd.read_csv(EVAL_DIR / "B_v3_lagFA_SA_SI_2010_2022_predictions.csv")
    b = b[b.model == "Gradient Boosting"][["year", "subsidiary", "predicted"]]
    m = roll.merge(b, left_on=["year", "subsidiary_name"], right_on=["year", "subsidiary"], suffixes=("", "_evaluated"))
    m = m.rename(columns={"predicted": "evaluated_prediction"})
    m["difference"] = (m.predicted_clipped - m.evaluated_prediction).abs()
    return m[["year", "subsidiary_name", "actual", "predicted_clipped", "evaluated_prediction", "difference"]]


def run() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    s, h = samples_and_history(V3_DIR, "other_outcome_views_v3.csv")
    s = s.dropna(subset=NUMERIC).reset_index(drop=True)
    views = pd.read_csv(V3_DIR / "other_outcome_views_v3.csv")
    roll = rolling_shap(s)
    future = outlook_shap(s, h, views)
    contrib = ["subsidiary"] + NUMERIC
    for df in (roll, future):
        df["additivity_error"] = (df.base_value + df[contrib].sum(axis=1) - df.model_output).abs()
    importance = pd.DataFrame({"feature": contrib, "label": [FEATURE_LABELS[c] for c in contrib],
                               "mean_abs_shap": [roll[c].abs().mean() for c in contrib]}).sort_values("mean_abs_shap", ascending=False)
    comp = compare_with_evaluation(roll)
    differing = comp[comp.difference > 1e-9]
    roll.to_csv(OUT / "shap_rolling_2010_2022.csv", index=False)
    future.to_csv(OUT / "shap_outlook_2023.csv", index=False)
    importance.round(4).to_csv(OUT / "shap_global_importance.csv", index=False)
    comp.to_csv(OUT / "comparison_with_evaluated_model.csv", index=False)
    mae = lambda col: float((comp.actual - comp[col]).abs().mean())
    manifest = {
        "model": "GradientBoostingRegressor(n_estimators=100, max_depth=3, learning_rate=0.1, min_samples_leaf=5), raw count inputs",
        "seed": SEED, "features": FEATURE_LABELS,
        "explainer": "shap.TreeExplainer, interventional, background = all training rows of that year",
        "shap_version": shap.__version__, "test_years": [int(roll.year.min()), int(roll.year.max())],
        "n_explained": len(roll), "n_outlook": len(future),
        "max_additivity_error": float(max(roll.additivity_error.max(), future.additivity_error.max())),
        "relation_to_evaluated_model": {
            "rows_compared": len(comp), "rows_identical": int(len(comp) - len(differing)),
            "rows_differing": differing[["year", "subsidiary_name", "difference"]].round(4).to_dict("records"),
            "mae_evaluated_scaled_inputs": round(mae("evaluated_prediction"), 3),
            "mae_this_model_raw_inputs": round(mae("predicted_clipped"), 3)},
        "caution": "Explains the model's predictions; not causal; model not more accurate than a 3-year average."}
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print(importance.to_string(index=False))
    print(f"explained {len(roll)} hindcast + {len(future)} 2023 predictions; max additivity error {manifest['max_additivity_error']:.2e}")
    print("vs evaluated model:", manifest["relation_to_evaluated_model"])
    return manifest


if __name__ == "__main__":
    run()
