"""Reproducibility tests for the target-v3 evaluation."""
import pandas as pd

from ml.evaluation.evaluate_v3 import OUT, PRIMARY_FIRST, samples_and_history
from ml.build_target_v3 import OUT as V3_DIR
from ml.evaluation.rolling_origin import rolling_origin, summarise


def test_primary_experiment_reproduces_saved_results():
    s, h = samples_and_history(V3_DIR)
    summary = summarise(rolling_origin(s, h, ["lag1_fatal_accidents"], PRIMARY_FIRST)).set_index("model")
    saved = pd.read_csv(OUT / "A_v3_lagFA_2010_2022_summary.csv").set_index("model")
    pd.testing.assert_series_equal(summary.mae, saved.mae, check_exact=False, atol=1e-9)
    assert int(summary.loc["Persistence (prior year)", "n_test"]) == 100


def test_predictors_come_only_from_earlier_years():
    s, h = samples_and_history(V3_DIR, "other_outcome_views_v3.csv")
    lookup = h.set_index(["year", "subsidiary"]).fatal_accidents
    for r in s.itertuples():
        assert lookup[(r.year - 1, r.subsidiary)] == r.lag1_fatal_accidents
    preds = pd.read_csv(OUT / "A_v3_lagFA_2010_2022_predictions.csv")
    train_max = preds.groupby("year").n_train.first()
    assert (train_max.diff().dropna() >= 0).all()  # expanding window, refitted each year
