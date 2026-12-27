"""Exploratory Indian-only chronological hindcast using eligible target v1.

Writes versioned outputs, never overwrites the earlier 200-row demonstration.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import PoissonRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, mean_poisson_deviance
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[1]
TARGET_PATH = ROOT / "indian_coal_safety_data/fatal_accident_target_table_v1_20261027/fatal_accident_target_table.csv"
OUT = ROOT / "indian_coal_safety_data/capstone_submission_policy_target_v1_20261027"
SUBS = ("BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL")
FEATURES = ["subsidiary", "lag1_fatal_accidents"]
TRAIN_YEARS = (2000, 2006)
TEST_YEARS = (2007, 2009)
EPS = 1e-9


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def load_target() -> pd.DataFrame:
    df = pd.read_csv(TARGET_PATH)
    required = {
        "observation_id", "entity_id", "entity_name", "aggregation_level",
        "reporting_year", "year_basis", "target_measure", "fatal_accidents",
        "target_eligibility_status", "source_document_title", "source_edition",
        "source_table", "source_page_locator", "source_status",
        "source_verification_status", "source_url",
    }
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing target fields: {sorted(missing)}")
    if len(df) != 110:
        raise ValueError(f"Expected reviewed v1 target rows (110); got {len(df)}")
    if df["observation_id"].duplicated().any() or df.duplicated(["entity_id", "reporting_year"]).any():
        raise ValueError("Duplicate observation or subsidiary-year key")
    if set(df["entity_name"]) != set(SUBS) or set(df["aggregation_level"]) != {"CIL subsidiary"}:
        raise ValueError("Unexpected entity or aggregation level")
    if set(df["target_measure"]) != {"fatal_accidents"} or set(df["year_basis"]) != {"calendar_year"}:
        raise ValueError("Target measure or year basis differs from specification")
    if not df["target_eligibility_status"].eq("eligible_complete_year_nonconflicting").all():
        raise ValueError("Non-eligible record found in target table")
    y = pd.to_numeric(df["fatal_accidents"], errors="coerce")
    if y.isna().any() or (y < 0).any() or not np.equal(y, np.floor(y)).all():
        raise ValueError("Target values must be nonnegative integers")
    df["reporting_year"] = pd.to_numeric(df["reporting_year"], errors="raise").astype(int)
    df["fatal_accidents"] = y.astype(int)
    return df.sort_values(["reporting_year", "entity_name"]).reset_index(drop=True)


def make_exact_lag_samples(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    ix = df.set_index(["reporting_year", "entity_id"], drop=False)
    for _, cur in df.iterrows():
        year = int(cur.reporting_year)
        key = (year - 1, cur.entity_id)
        if key not in ix.index:
            continue
        prev = ix.loc[key]
        if isinstance(prev, pd.DataFrame):
            raise ValueError(f"Duplicate lag key: {key}")
        rows.append({
            "target_year": year, "subsidiary": cur.entity_name,
            "lag1_fatal_accidents": int(prev.fatal_accidents),
            "fatal_accidents": int(cur.fatal_accidents),
            "feature_observation_id": prev.observation_id,
            "feature_source_document": prev.source_document_title,
            "feature_source_edition": prev.source_edition,
            "feature_source_table": prev.source_table,
            "feature_source_page": prev.source_page_locator,
            "feature_source_status": prev.source_status,
            "feature_verification_status": prev.source_verification_status,
            "feature_source_url": prev.source_url,
            "target_observation_id": cur.observation_id,
            "target_source_document": cur.source_document_title,
            "target_source_edition": cur.source_edition,
            "target_source_table": cur.source_table,
            "target_source_page": cur.source_page_locator,
            "target_source_status": cur.source_status,
            "target_verification_status": cur.source_verification_status,
            "target_source_url": cur.source_url,
        })
    out = pd.DataFrame(rows).sort_values(["target_year", "subsidiary"]).reset_index(drop=True)
    if out.duplicated(["target_year", "subsidiary"]).any():
        raise ValueError("Duplicate lag sample key")
    return out


def build_model() -> Pipeline:
    transform = ColumnTransformer([
        ("subsidiary", OneHotEncoder(handle_unknown="ignore", drop="first"), ["subsidiary"]),
        ("prior_count", StandardScaler(), ["lag1_fatal_accidents"]),
    ])
    return Pipeline([
        ("features", transform),
        ("poisson", PoissonRegressor(alpha=1.0, max_iter=2000, tol=1e-9)),
    ])


def metric(name: str, actual, prediction) -> dict:
    pred = np.clip(np.asarray(prediction, dtype=float), EPS, None)
    actual = np.asarray(actual, dtype=float)
    return {
        "model": name,
        "n_test_observations": len(actual),
        "mae": mean_absolute_error(actual, pred),
        "rmse": np.sqrt(mean_squared_error(actual, pred)),
        "mean_poisson_deviance": mean_poisson_deviance(actual, pred),
    }


def run() -> dict:
    if OUT.exists() and any(OUT.iterdir()):
        raise FileExistsError(f"Refusing to overwrite output directory: {OUT}")
    OUT.mkdir(parents=True, exist_ok=True)
    target = load_target()
    samples = make_exact_lag_samples(target)
    train = samples[samples.target_year.between(*TRAIN_YEARS)].copy()
    test = samples[samples.target_year.between(*TEST_YEARS)].copy()
    if (len(samples), len(train), len(test)) != (87, 52, 23):
        raise ValueError(f"Unexpected coverage: all={len(samples)}, train={len(train)}, test={len(test)}")
    by_year = test.groupby("target_year").size().to_dict()
    if by_year != {2007: 7, 2008: 8, 2009: 8}:
        raise ValueError(f"Unexpected exact-lag test coverage: {by_year}")

    model = build_model().fit(train[FEATURES], train.fatal_accidents)
    poisson = np.clip(model.predict(test[FEATURES]), EPS, None)
    persistence = test.lag1_fatal_accidents.to_numpy(dtype=float)
    global_mean = np.repeat(float(train.fatal_accidents.mean()), len(test))
    comparison = pd.DataFrame([
        metric("Persistence (prior-year count)", test.fatal_accidents, persistence),
        metric("Training-period global mean", test.fatal_accidents, global_mean),
        metric("Pooled Poisson (subsidiary + prior-year count)", test.fatal_accidents, poisson),
    ])
    predictions = test.copy()
    predictions["persistence_prediction"] = persistence
    predictions["training_global_mean_prediction"] = global_mean
    predictions["poisson_expected_count"] = poisson
    predictions["poisson_rounded_count_for_display"] = np.rint(poisson).astype(int)
    predictions["poisson_absolute_error"] = np.abs(predictions.fatal_accidents - poisson)
    predictions.to_csv(OUT / "out_of_time_predictions.csv", index=False)
    comparison.to_csv(OUT / "model_comparison.csv", index=False)
    target.to_csv(OUT / "eligible_fatal_accident_target.csv", index=False)
    samples.to_csv(OUT / "exact_lag_samples.csv", index=False)
    joblib.dump(model, OUT / "poisson_hindcast_model.joblib")

    transformer = model.named_steps["features"]
    estimator = model.named_steps["poisson"]
    names = transformer.get_feature_names_out().tolist()
    pd.DataFrame({
        "feature": names,
        "coefficient_log_expected_count": estimator.coef_,
        "interpretation": "model association, not causal",
    }).to_csv(OUT / "model_coefficients.csv", index=False)
    matrix = transformer.transform(test[FEATURES])
    dense = matrix.toarray() if hasattr(matrix, "toarray") else np.asarray(matrix)
    contribution = dense * estimator.coef_[None, :]
    explanations = []
    for i, (_, row) in enumerate(test.iterrows()):
        for j, feature in enumerate(names):
            explanations.append({
                "target_year": int(row.target_year), "subsidiary": row.subsidiary,
                "feature": feature,
                "contribution_to_log_expected_count": float(contribution[i, j]),
                "feature_observation_id": row.feature_observation_id,
                "target_observation_id": row.target_observation_id,
                "method": "Poisson coefficient decomposition; not SHAP",
            })
    pd.DataFrame(explanations).to_csv(OUT / "hindcast_feature_contributions.csv", index=False)

    manifest = {
        "pipeline": "ml/india_policy_target_pipeline.py",
        "target_input": str(TARGET_PATH.relative_to(ROOT)),
        "target_sha256": sha256(TARGET_PATH),
        "target_rows": len(target), "exact_lag_samples": len(samples),
        "training_target_years": list(TRAIN_YEARS), "training_samples": len(train),
        "test_target_years": list(TEST_YEARS), "test_samples": len(test),
        "test_samples_by_year": {str(k): int(v) for k, v in by_year.items()},
        "features": FEATURES,
        "target": "calendar-year fatal-accident count by CIL subsidiary",
        "random_split": False, "point_in_time_availability_verified": False,
        "evaluation": "small retrospective chronological hindcast; exploratory only",
        "foreign_data_used": False,
    }
    (OUT / "pipeline_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return {
        "target_rows": len(target), "lag_samples": len(samples),
        "train_rows": len(train), "test_rows": len(test),
        "test_by_year": manifest["test_samples_by_year"],
        "metrics": comparison.to_dict("records"),
        "output": str(OUT.relative_to(ROOT)),
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
