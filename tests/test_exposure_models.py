"""Tests for the exposure-offset count models (target v2 + DGMS SOM exposure)."""
import numpy as np
import pandas as pd
import pytest
from scipy.optimize import minimize

import ml.evaluation.exposure_models as em


@pytest.fixture(scope="module")
def data():
    history = em.load_history()
    return history, em.make_samples(history)


def test_offset_glm_matches_direct_offset_likelihood():
    """Rate target + exposure weights must equal a Poisson GLM with log(exposure) offset."""
    rng = np.random.default_rng(0)
    x = rng.normal(size=60)
    exposure = rng.uniform(5e6, 2e7, size=60)  # manshift scale, the case that broke unscaled weights
    y = rng.poisson(np.exp(-15 + 0.4 * x) * exposure)

    def nll(b):
        eta = b[0] + b[1] * x + np.log(exposure)
        return np.sum(np.exp(eta) - y * eta)

    direct = minimize(nll, x0=[np.log(y.sum() / exposure.sum()), 0.0], method="BFGS").x
    m = em.OffsetGLM(em.glm(["x"], False, alpha=0.0)).fit(pd.DataFrame({"x": x}), y, exposure)
    pred = m.predict(pd.DataFrame({"x": [0.0, 1.0]}), [1.0, 1.0])
    assert np.log(pred[0]) == pytest.approx(direct[0], abs=1e-3)
    assert np.log(pred[1] / pred[0]) == pytest.approx(direct[1], abs=1e-3)


def test_every_predictor_comes_from_the_previous_year(data):
    history, samples = data
    h = history.set_index(["year", "subsidiary"])
    for r in samples.itertuples():
        prev = h.loc[(r.year - 1, r.subsidiary)]
        assert r.exposure_lag1 == prev.manshifts_total
        assert r.lag1_fatal_accidents == prev.fatal_accidents
    assert samples.groupby("year").size().to_dict() == {2011: 8, 2012: 8, 2013: 8, 2014: 8, 2015: 8, 2016: 4}


def test_penalty_varies_at_call_time():
    old = em.ALPHA
    try:
        em.ALPHA = 7.0
        assert em.glm(["a"], True).named_steps["model"].alpha == 7.0
    finally:
        em.ALPHA = old


def test_saved_results_reproduce(data):
    history, samples = data
    summary = em.summarise(em.rolling_origin(history, samples)).set_index("model")
    saved = pd.read_csv(em.OUT / "rolling_origin_summary.csv").set_index("model")
    pd.testing.assert_series_equal(summary.mae, saved.mae, check_exact=False, atol=1e-9)
    assert summary.loc["GLM offset: subsidiary effects", "ci95_high"] < 0  # better than persistence
    assert em.dispersion(samples)["dispersion"] < 1.2  # no overdispersion
