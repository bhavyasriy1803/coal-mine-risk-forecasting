"""Noise floor for the fatal-accident back-test (2010-2022, 100 predictions).

Question: if a model knew each subsidiary-year's TRUE expected count exactly, how big
would its error still be, only because accidents are random (Poisson)?
For a Poisson count with mean mu, the smallest possible expected absolute error of any
point prediction is E|X - median(X)|. We average that over the 100 test cases.

mu is not observed, so two estimates of it are used (a range, not one number):
  A) mu = the 3-year-average prediction of that case
  B) mu = centred 3-year mean of the actual counts (year-1, year, year+1; an 'oracle'
     that is allowed to look at the future)
Writes only to the folder this script sits in. Run: venv/bin/python -m <path> or python this file.
"""
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import poisson

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1] if (HERE.parents[1] / "indian_coal_safety_data").exists() else HERE
EVAL = ROOT / "indian_coal_safety_data" / "evaluation_v3_20261028"
TARGET = ROOT / "indian_coal_safety_data" / "fatal_accident_target_table_v3_20261028" / "fatal_accident_target_table.csv"

def floor_mae(mu):
    mu = max(float(mu), 1e-9)
    k = np.arange(0, int(mu + 12 * np.sqrt(mu) + 30))
    p = poisson.pmf(k, mu)
    med = poisson.median(mu)
    return float((p * np.abs(k - med)).sum())

def main(eval_dir=EVAL, target_csv=TARGET, out_dir=HERE):
    preds = pd.read_csv(eval_dir / "A_v3_lagFA_2010_2022_predictions.csv")
    r3 = preds[preds.model == "Rolling 3-year mean"].copy()
    hist = pd.read_csv(target_csv)[["reporting_year", "entity_name", "fatal_accidents"]]
    h = hist.set_index(["entity_name", "reporting_year"]).fatal_accidents

    def centred(row):
        vals = [h.get((row.subsidiary, y)) for y in (row.year - 1, row.year, row.year + 1)]
        vals = [v for v in vals if v is not None and not pd.isna(v)]
        return float(np.mean(vals))

    r3["mu_A"] = r3.predicted
    r3["mu_B"] = r3.apply(centred, axis=1)
    r3["floor_A"] = r3.mu_A.map(floor_mae)
    r3["floor_B"] = r3.mu_B.map(floor_mae)
    r3["abs_err"] = (r3.actual - r3.predicted).abs()

    mae = r3.abs_err.mean()
    mean_actual = r3.actual.mean()
    summary = pd.DataFrame([
        {"quantity": "n_test_predictions", "value": len(r3)},
        {"quantity": "mean_actual_fatal_accidents", "value": round(mean_actual, 3)},
        {"quantity": "mae_rolling_3yr", "value": round(mae, 3)},
        {"quantity": "mae_as_pct_of_mean_actual", "value": round(100 * mae / mean_actual, 1)},
        {"quantity": "noise_floor_A_mu_from_3yr_prediction", "value": round(r3.floor_A.mean(), 3)},
        {"quantity": "noise_floor_B_mu_from_centred_actuals", "value": round(r3.floor_B.mean(), 3)},
        {"quantity": "gap_mae_minus_floor_A", "value": round(mae - r3.floor_A.mean(), 3)},
        {"quantity": "gap_mae_minus_floor_B", "value": round(mae - r3.floor_B.mean(), 3)},
    ])
    out_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(out_dir / "noise_floor_summary.csv", index=False)
    r3[["year", "subsidiary", "actual", "predicted", "abs_err", "mu_B", "floor_A", "floor_B"]].round(3).to_csv(
        out_dir / "noise_floor_by_case.csv", index=False)
    print(summary.to_string(index=False))
    return summary

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 3:
        main(Path(sys.argv[1]), Path(sys.argv[2]), Path.cwd())
    else:
        main()
