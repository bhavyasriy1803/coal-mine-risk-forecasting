"""Reproducible Indian-only company-level forecasting demonstration.

This pipeline intentionally uses CIL subsidiaries only and predicts the next
calendar year's fatal-accident count. It never reads data/raw/ or other MSHA
artifacts. Historical source vintages are retained in the derived panel.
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
INDIA = ROOT / "indian_coal_safety_data"
OUT = INDIA / "capstone_submission_20261026"
ENTITIES = ["BCCL", "CCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL"]
SUBSIDIARIES = ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL"]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _record(**kwargs) -> dict:
    return kwargs


def build_source_panel() -> pd.DataFrame:
    rows: list[dict] = []

    # 1999: directly inspected DGMS owner-wise table carried in the prior
    # source-observation ledger. CIL aggregate is deliberately excluded.
    p1999 = INDIA / "historical_company_safety/expansion_1999_2025/historical_company_safety_source_observations_v2.csv"
    hist_sources = pd.read_csv(p1999)
    base = hist_sources[
        (hist_sources["reporting_year"] == 1999)
        & (hist_sources["entity_name"].isin(SUBSIDIARIES))
        & (hist_sources["source_id"] == "DGMS_AR2006_T2.8_T2.9_1999")
    ]
    if len(base) != 8:
        raise ValueError(f"Expected 8 source-checked 1999 subsidiary rows; found {len(base)}")
    for r in base.to_dict("records"):
        rows.append(_record(
            reporting_year=1999, subsidiary=r["entity_name"],
            fatal_accidents=int(r["fatal_accidents"]), source_observation_id=r["source_id"],
            source_organization="DGMS", source_document=r["source_vintage"],
            source_table=r["table_number_or_heading"], printed_page=r["printed_page"],
            pdf_page=r["PDF_page"], source_url=r["source_url"],
            reporting_status=r["provisional_or_final"],
            source_verification=r["verification_status"],
            inherited_candidate_value=np.nan,
            source_selection="Directly inspected 1999 DGMS table row; subsidiary only",
            source_issue_note=r["limitations"],
        ))

    # 2000–2016: the earlier audited 153-row panel. Use its eight subsidiary
    # rows and retain its exact cited publication vintage and status.
    pa = INDIA / "historical_company_safety/historical_company_safety_2000_2016.csv"
    hist = pd.read_csv(pa)
    hist = hist[hist["company_or_subsidiary"].isin(SUBSIDIARIES)]
    if len(hist) != 17 * 8:
        raise ValueError(f"Expected 136 subsidiary rows in historical panel; found {len(hist)}")
    for r in hist.to_dict("records"):
        year = int(r["reference_year"])
        issue = {
            2005: "DGMS later report has BCCL/WCL allocation 14/11 vs this cited vintage 15/10; aggregate agrees.",
            2009: "MoC source table notes 2009–2011 data as provisional.",
            2010: "Official MoC/DGMS source vintages disagree on subsidiary allocation; preserve cited vintage.",
            2011: "Official MoC/DGMS subsidiary totals differ; preserve cited vintage.",
            2012: "DGMS annual-report figures are marked provisional.",
            2013: "MoC table states CIL figures are subject to DGMS reconciliation.",
            2014: "DGMS Standard Note differs from the inherited MoC subsidiary values; preserve cited vintage.",
            2015: "Official MoC/DGMS vintages conflict; preserve cited vintage.",
            2016: "Known later revision concerns fatalities; fatal-accident count is a separate measure.",
        }.get(year, "")
        rows.append(_record(
            reporting_year=year, subsidiary=r["company_or_subsidiary"],
            fatal_accidents=int(r["fatal_accidents"]),
            source_observation_id=f"historical_A:{year}:{r['company_or_subsidiary']}",
            source_organization="DGMS / Ministry of Coal (as cited by audited panel)",
            source_document=r["source_report"], source_table=r["source_table"],
            printed_page=r["source_page"], pdf_page="Not consistently recorded",
            source_url=r["source_url"], reporting_status=r["reporting_status"],
            source_verification="Prior audit: value matched its cited official table; source-vintage conflicts remain where noted",
            inherited_candidate_value=np.nan,
            source_selection="Existing audited panel's cited table vintage; no averaging or cross-source substitution",
            source_issue_note=issue or r.get("verification_notes", ""),
        ))

    # 2017–2023: take the inspected direct-source value from the prior
    # row-level verification ledger, never the stale inherited candidate.
    pl = INDIA / "project_audit_20261026_fatal_accident_verification/fatal_accident_source_verification_ledger_1999_2025.csv"
    ledger = pd.read_csv(pl)
    ledger = ledger[ledger["calendar_year"].between(2017, 2023)]
    if len(ledger) != 7 * 8 or ledger["fatal_accident_count_direct_source"].isna().any():
        raise ValueError("2017–2023 source ledger is incomplete or lacks direct-source counts")
    for r in ledger.to_dict("records"):
        year = int(r["calendar_year"])
        direct = int(r["fatal_accident_count_direct_source"])
        issue = ""
        if r["fatal_accident_count_candidate"] != direct:
            issue = f"Inherited candidate {int(r['fatal_accident_count_candidate'])} differs from inspected source value {direct}."
        if year == 2021:
            issue = (issue + " " if issue else "") + "MoC vintages report 23 vs 27 CIL; DGMS reports 32. Selected value is this ledger's later MoC vintage; disagreement unresolved."
        if year == 2022:
            issue = (issue + " " if issue else "") + "Candidate panel includes stale/misaligned values; selected value is direct MoC 2023–24 Table 4. DGMS reports CCL 3 vs MoC 2 and omits MCL/NEC."
        if year == 2017 and r["normalized_entity_code"] == "MCL":
            issue = (issue + " " if issue else "") + "Full-year source value 5 replaces an inherited November-only candidate 4."
        rows.append(_record(
            reporting_year=year, subsidiary=r["normalized_entity_code"],
            fatal_accidents=direct,
            source_observation_id=f"fatal_verification:{year}:{r['normalized_entity_code']}",
            source_organization=r["primary_source_organization"],
            source_document=r["exact_source_title"], source_table=r["table_or_annexure"],
            printed_page=r["printed_page"], pdf_page=r["pdf_page"],
            source_url=r["source_url"], reporting_status=r["source_status"],
            source_verification=r["verification_classification"],
            inherited_candidate_value=r["fatal_accident_count_candidate"],
            source_selection="Directly inspected Ministry of Coal table value; source vintage and caveats retained",
            source_issue_note=issue or r["alternate_or_conflicting_value_and_source"],
        ))

    panel = pd.DataFrame(rows).sort_values(["reporting_year", "subsidiary"]).reset_index(drop=True)
    if panel.duplicated(["reporting_year", "subsidiary"]).any():
        raise ValueError("Duplicate subsidiary-year in selected source panel")
    expected = {(y, e) for y in range(1999, 2024) for e in SUBSIDIARIES}
    observed = set(zip(panel.reporting_year, panel.subsidiary))
    if observed != expected:
        raise ValueError(f"Expected 200 unique subsidiary-year observations, found {len(observed)}")
    if (panel["fatal_accidents"] < 0).any():
        raise ValueError("Negative fatal-accident count")
    return panel


def make_samples(panel: pd.DataFrame) -> pd.DataFrame:
    records = []
    lookup = panel.set_index(["reporting_year", "subsidiary"])
    for r in panel.to_dict("records"):
        year = int(r["reporting_year"])
        if year == 1999:
            continue
        prior = lookup.loc[(year - 1, r["subsidiary"])]
        records.append({
            "target_year": year,
            "subsidiary": r["subsidiary"],
            "lag1_fatal_accidents": int(prior["fatal_accidents"]),
            "fatal_accidents_next_year": int(r["fatal_accidents"]),
            "feature_source_observation_id": prior["source_observation_id"],
            "feature_source_document": prior["source_document"],
            "target_source_observation_id": r["source_observation_id"],
            "target_source_document": r["source_document"],
            "target_source_table": r["source_table"],
            "target_printed_page": r["printed_page"],
            "target_pdf_page": r["pdf_page"],
            "target_source_url": r["source_url"],
            "target_reporting_status": r["reporting_status"],
            "target_verification_status": r["source_verification"],
            "target_source_issue_note": r["source_issue_note"],
            "split": "train_candidate" if year <= 2016 else "test_candidate",
        })
    return pd.DataFrame(records).sort_values(["target_year", "subsidiary"]).reset_index(drop=True)


def inventory_indian_tables() -> pd.DataFrame:
    records = []
    source_panel_inputs = {
        "historical_company_safety_2000_2016.csv",
        "historical_company_safety_source_observations_v2.csv",
        "fatal_accident_source_verification_ledger_1999_2025.csv",
    }
    for path in sorted(INDIA.rglob("*.csv")):
        if OUT in path.parents or path == OUT:
            continue
        try:
            frame = pd.read_csv(path, low_memory=False)
            rows, cols = frame.shape
            missing = int(frame.isna().sum().sum())
            duplicate_rows = int(frame.duplicated().sum())
            columns = " | ".join(str(c) for c in frame.columns)
        except Exception as exc:
            rows, cols, missing, duplicate_rows, columns = None, None, None, None, f"READ_ERROR: {exc}"
        rel = str(path.relative_to(ROOT))
        selected = path.name in source_panel_inputs
        descriptive_only = path.name == "lok_sabha_q181_mine_accidents_2020_2024.csv"
        mixed_level_excluded = path.name == "expanded_indian_safety_data.csv"
        records.append({
            "file_path": rel,
            "rows": rows,
            "columns_count": cols,
            "missing_cells": missing,
            "duplicate_full_rows": duplicate_rows,
            "column_names": columns,
            "selected_as_model_input": selected,
            "use_status": (
                "selected source input; see source policy" if selected else
                "separate descriptive mine-level display only; not used to fit company model" if descriptive_only else
                "mixed-level dataset excluded from model fitting" if mixed_level_excluded else
                "inventory/provenance only; not automatically included in model"
            ),
        })
    result = pd.DataFrame(records)
    result.to_csv(OUT / "indian_csv_inventory.csv", index=False)
    return result


def build_model() -> Pipeline:
    transform = ColumnTransformer([
        ("subsidiary", OneHotEncoder(handle_unknown="ignore", drop="first"), ["subsidiary"]),
        ("prior_count", StandardScaler(), ["lag1_fatal_accidents"]),
    ])
    return Pipeline([
        ("features", transform),
        ("poisson", PoissonRegressor(alpha=1.0, max_iter=2000, tol=1e-9)),
    ])


def metric_row(name: str, y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    pred = np.clip(np.asarray(y_pred, dtype=float), 1e-9, None)
    actual = np.asarray(y_true, dtype=float)
    return {
        "model": name,
        "n_test_observations": int(len(actual)),
        "mae": float(mean_absolute_error(actual, pred)),
        "rmse": float(np.sqrt(mean_squared_error(actual, pred))),
        "mean_poisson_deviance": float(mean_poisson_deviance(actual, pred)),
    }


def run() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    panel = build_source_panel()
    samples = make_samples(panel)
    panel.to_csv(OUT / "company_year_selected_source.csv", index=False)
    samples.to_csv(OUT / "company_year_model_samples.csv", index=False)
    inventory = inventory_indian_tables()
    annual = panel.groupby("reporting_year").agg(
        subsidiary_rows=("subsidiary", "nunique"),
        sum_of_subsidiary_counts=("fatal_accidents", "sum"),
        min_subsidiary_count=("fatal_accidents", "min"),
        max_subsidiary_count=("fatal_accidents", "max"),
    ).reset_index()
    annual["interpretation"] = "Arithmetic sum of eight selected subsidiary rows; not a separate CIL aggregate observation"
    annual.to_csv(OUT / "annual_subsidiary_summary.csv", index=False)
    panel.groupby("subsidiary").fatal_accidents.agg(
        observations="count", total_across_period="sum", mean="mean", median="median", minimum="min", maximum="max"
    ).reset_index().to_csv(OUT / "subsidiary_summary.csv", index=False)

    train = samples[samples.target_year.between(2000, 2016)].copy()
    test = samples[samples.target_year.between(2017, 2023)].copy()
    if len(train) != 136 or len(test) != 56:
        raise ValueError(f"Unexpected split sizes: train={len(train)}, test={len(test)}")

    model = build_model()
    model.fit(train[["subsidiary", "lag1_fatal_accidents"]], train["fatal_accidents_next_year"])
    model_pred = model.predict(test[["subsidiary", "lag1_fatal_accidents"]])
    baseline_pred = test["lag1_fatal_accidents"].to_numpy(dtype=float)
    metrics = [
        metric_row("Persistence baseline (last year's count)", test.fatal_accidents_next_year, baseline_pred),
        metric_row("Pooled Poisson regression (subsidiary + lag-1 count)", test.fatal_accidents_next_year, model_pred),
    ]
    pd.DataFrame(metrics).to_csv(OUT / "model_comparison.csv", index=False)
    predictions = test.copy()
    predictions["persistence_prediction"] = baseline_pred
    predictions["poisson_prediction_mean"] = model_pred
    predictions["poisson_prediction_rounded_for_display"] = np.rint(model_pred).astype(int)
    predictions["poisson_absolute_error"] = np.abs(predictions.fatal_accidents_next_year - model_pred)
    predictions.to_csv(OUT / "out_of_time_predictions.csv", index=False)

    # Transparent linear-model explanations on the log expected-count scale.
    pre = model.named_steps["features"]
    reg = model.named_steps["poisson"]
    feature_names = pre.get_feature_names_out().tolist()
    coefficients = pd.DataFrame({"feature": feature_names, "coefficient_log_mean": reg.coef_})
    coefficients.loc[len(coefficients)] = ["intercept", reg.intercept_]
    coefficients.to_csv(OUT / "model_coefficients.csv", index=False)
    transformed = pre.transform(test[["subsidiary", "lag1_fatal_accidents"]])
    contributions = np.asarray(transformed * reg.coef_).astype(float)
    xai = pd.DataFrame({
        "feature": feature_names,
        "mean_absolute_log_mean_contribution_on_test": np.mean(np.abs(contributions), axis=0),
        "coefficient_log_mean": reg.coef_,
    }).sort_values("mean_absolute_log_mean_contribution_on_test", ascending=False)
    xai.to_csv(OUT / "feature_contributions.csv", index=False)

    final_model = build_model()
    final_model.fit(samples[["subsidiary", "lag1_fatal_accidents"]], samples["fatal_accidents_next_year"])
    joblib.dump(final_model, OUT / "india_company_fatal_accident_poisson.joblib")
    last_year = panel["reporting_year"].max()
    forecast_input = panel[panel.reporting_year == last_year][["subsidiary", "fatal_accidents"]].rename(
        columns={"fatal_accidents": "lag1_fatal_accidents"}
    )
    forecast_input["forecast_year"] = int(last_year + 1)
    forecast_input["model_prediction_mean"] = final_model.predict(forecast_input[["subsidiary", "lag1_fatal_accidents"]])
    forecast_input["persistence_prediction"] = forecast_input["lag1_fatal_accidents"]
    forecast_input.to_csv(OUT / "next_year_forecast_demo.csv", index=False)

    # Preserve all known source conflicts as an issue-level register, copied
    # from the prior primary-source audit and the newer DGMS investigation.
    issue_sources = [
        INDIA / "project_audit_20261026_fatal_accident_verification/fatal_accident_discrepancy_register_1999_2025.csv",
        INDIA / "project_audit_20261026_dgms_discrepancy_investigation/updated_discrepancy_register.csv",
    ]
    issue_frames = []
    for source in issue_sources:
        if source.exists():
            part = pd.read_csv(source)
            part.insert(0, "register_source_path", str(source.relative_to(ROOT)))
            issue_frames.append(part)
    if issue_frames:
        pd.concat(issue_frames, ignore_index=True, sort=False).to_csv(OUT / "source_vintage_exceptions.csv", index=False)

    comparison_input = {
        "task": "next-calendar-year fatal-accident count per CIL subsidiary",
        "features": ["subsidiary identity", "previous calendar year's fatal_accidents"],
        "target": "fatal_accidents_next_year",
        "train_candidate_years": "2000-2016 targets (features from 1999-2015)",
        "test_candidate_years": "2017-2023 targets (features from 2016-2022)",
        "held_out_candidate_years": "2024-2025 (not scored; 2025 source is through November)",
        "training_observations": int(len(train)),
        "testing_observations": int(len(test)),
        "independent_subsidiaries": 8,
        "cil_aggregate_included": False,
        "model_type": "sklearn PoissonRegressor with one-hot subsidiary and standardized lag-1 count",
        "preprocessing_fit_on_training_only": True,
        "source_policy": "Use source panel value from cited official table; for 2017-2023 use inspected direct Ministry of Coal source value, including the later 2021 vintage and corrected 2022 table values. Preserve alternatives in source_vintage_exceptions.csv. This policy does not resolve DGMS/MoC disagreements.",
        "metrics": metrics,
        "source_panel_sha256": sha256(OUT / "company_year_selected_source.csv"),
        "mine_level_source_sha256": sha256(INDIA / "mine_level/lok_sabha_q181_mine_accidents_2020_2024.csv"),
        "indian_csv_inventory_file_count": int(len(inventory)),
        "status": "limited source-vintage-conditional demonstration; not a mine-level or exposure-adjusted risk model",
    }
    (OUT / "pipeline_manifest.json").write_text(json.dumps(comparison_input, indent=2))
    return comparison_input


if __name__ == "__main__":
    result = run()
    print(json.dumps(result, indent=2))
