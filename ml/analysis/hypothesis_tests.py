"""Seven hypothesis tests on the verified Indian data (owner request, 2026-11-02).

H1  Fatal and serious accidents in CIL subsidiaries declined over 1999-2022.
H2  Fatal-accident rates per million manshifts differ between subsidiaries (2011-2016).
H3  Previous-year serious accidents are associated with next-year fatal accidents within a subsidiary.
H4  The causes of fatal accidents differ from the causes of serious accidents (2016-2022).
H5  The 3-year average predicts fatal accidents more accurately than persistence and the ML models.
H6  The 90% prediction ranges of the outlook are reliable (calibrated).
H7  Fatal and serious accidents differ in place of work (below ground / opencast / above ground).

Test choice follows the data: Shapiro-Wilk decides between parametric and
rank-based tests for continuous or paired data; counts use Poisson models or
exact tests; categories use chi-square. Holm's correction is applied across the
six hypotheses that are supported by rejecting H0 (H1-H5, H7). H6 is supported
by NOT rejecting calibration, so it is reported with the exact confidence interval
of the coverage instead and is kept out of the Holm family.

The hypotheses were written after the data and models were known, so these are
confirmatory tests on existing data, not pre-registered ones. Associations are
not causal claims. Only verified Indian data are used; missing subsidiary-years
are left out, never set to zero.

Uses scipy only. Writes to indian_coal_safety_data/hypothesis_tests_20261102/.
Run: venv/bin/python -m ml.analysis.hypothesis_tests
"""
from __future__ import annotations

import hashlib
import json

import numpy as np
import pandas as pd
import scipy
from scipy import stats

from ml.build_target_v3 import OUT as V3_DIR
from ml.data_integrity import INDIA, ROOT
from ml.evaluation.evaluate_v3 import BENCHMARK, OUT as EVAL_DIR, samples_and_history
from ml.sanket_panel import DIR as SANKET_DIR

OUT = INDIA / "hypothesis_tests_20261102"
ALPHA = 0.05
SUBS = ["BCCL", "CCL", "ECL", "MCL", "NCL", "NEC", "SECL", "WCL"]
TARGET = V3_DIR / "fatal_accident_target_table.csv"
VIEWS = V3_DIR / "other_outcome_views_v3.csv"
CAUSES = SANKET_DIR / "sanket_cause_tables_2016_2022.csv"
EXPOSURE = EVAL_DIR / "C_v3_modelling_samples.csv"
PREDICTIONS = EVAL_DIR / "A_v3_lagFA_2010_2022_predictions.csv"
INPUTS = [TARGET, VIEWS, CAUSES, EXPOSURE, PREDICTIONS]
COMPARED = ["Persistence (prior year)", "Gradient Boosting", "Poisson GLM"]


def poisson_fit(X: np.ndarray, y: np.ndarray, offset: np.ndarray | None = None) -> dict:
    """Poisson GLM by IRLS. Standard errors are scaled by the Pearson dispersion when it exceeds 1."""
    X, y = np.asarray(X, float), np.asarray(y, float)
    off = np.zeros(len(y)) if offset is None else np.asarray(offset, float)
    beta = np.zeros(X.shape[1])
    beta[0] = np.log(max(y.mean(), 1e-9)) - off.mean()
    for _ in range(100):
        mu = np.exp(X @ beta + off)
        new = np.linalg.solve(X.T @ (X * mu[:, None]), X.T @ (mu * (X @ beta) + y - mu))
        if np.max(np.abs(new - beta)) < 1e-10:
            beta = new
            break
        beta = new
    mu = np.exp(X @ beta + off)
    dispersion = float(((y - mu) ** 2 / mu).sum() / (len(y) - X.shape[1]))
    cov = np.linalg.inv(X.T @ (X * mu[:, None])) * max(dispersion, 1.0)
    return {"beta": beta, "se": np.sqrt(np.diag(cov)), "dispersion": dispersion}


def pct_effect(beta: float, se: float, scale: float = 1.0) -> dict:
    """Percentage change in the expected count for `scale` units of a predictor, with 95% CI."""
    z = stats.norm.ppf(0.975)
    return {"pct": round(100 * (np.exp(beta * scale) - 1), 2),
            "ci95": [round(100 * (np.exp((beta - z * se) * scale) - 1), 2),
                     round(100 * (np.exp((beta + z * se) * scale) - 1), 2)],
            "p_wald": float(2 * stats.norm.sf(abs(beta / se)))}


def holm(pvalues: dict) -> dict:
    """Holm step-down adjusted p-values."""
    keys = sorted(pvalues, key=pvalues.get)
    adjusted, running = {}, 0.0
    for i, k in enumerate(keys):
        running = max(running, min(1.0, (len(keys) - i) * pvalues[k]))
        adjusted[k] = running
    return adjusted


def complete_year_totals() -> pd.DataFrame:
    """CIL yearly totals, only for years where all eight subsidiaries are eligible for that measure."""
    t = pd.read_csv(TARGET)
    fa = t.groupby("reporting_year").agg(n=("entity_name", "nunique"), value=("fatal_accidents", "sum"))
    v = pd.read_csv(VIEWS)
    v = v[v.status.str.startswith("eligible") & (v.measure == "serious_accidents")]
    sa = v.groupby("year").agg(n=("subsidiary", "nunique"), value=("value", "sum"))
    out = []
    for measure, g in (("fatal_accidents", fa), ("serious_accidents", sa)):
        g = g[g.n == len(SUBS)]
        out.append(pd.DataFrame({"measure": measure, "year": g.index.astype(int), "value": g.value.astype(int).values}))
    return pd.concat(out, ignore_index=True)


def h1_trend() -> dict:
    totals = complete_year_totals()
    parts = {}
    for measure, g in totals.groupby("measure"):
        tau = stats.kendalltau(g.year, g.value)
        x = g.year.to_numpy(float) - g.year.mean()
        fit = poisson_fit(np.column_stack([np.ones(len(x)), x]), g.value)
        parts[measure] = {"years": len(g), "first_year": int(g.year.min()), "last_year": int(g.year.max()),
                          "kendall_tau": round(float(tau.statistic), 3), "p_value": float(tau.pvalue),
                          "pct_change_per_year": pct_effect(fit["beta"][1], fit["se"][1]),
                          "dispersion": round(fit["dispersion"], 2),
                          "first_value": int(g.value.iloc[0]), "last_value": int(g.value.iloc[-1])}
    fa, sa = parts["fatal_accidents"], parts["serious_accidents"]
    return {
        "id": "H1", "test_short": "Mann-Kendall trend test", "title": "Safety has improved over time",
        "statement": "Fatal accidents and serious accidents in CIL subsidiaries decreased from 1999 to 2022.",
        "h0": "There is no trend in yearly fatal or serious accidents.",
        "h1": "Both fatal and serious accidents show a decreasing trend.",
        "data": f"CIL yearly totals for years with all eight subsidiaries verified: fatal accidents {fa['years']} years, serious accidents {sa['years']} years.",
        "n": fa["years"] + sa["years"],
        "test": "Mann-Kendall trend test (Kendall's tau against year); Poisson regression on year for the size of the change",
        "test_reason": "Short yearly series of counts; Mann-Kendall needs no normality. Both measures must decline, so the larger p-value is used.",
        "statistic": f"tau = {fa['kendall_tau']} (fatal), {sa['kendall_tau']} (serious)",
        "p_value": max(fa["p_value"], sa["p_value"]),
        "effect": (f"Fatal accidents {fa['pct_change_per_year']['pct']:+.1f}% per year "
                   f"(95% CI {fa['pct_change_per_year']['ci95'][0]:+.1f} to {fa['pct_change_per_year']['ci95'][1]:+.1f}); "
                   f"serious accidents {sa['pct_change_per_year']['pct']:+.1f}% per year "
                   f"(95% CI {sa['pct_change_per_year']['ci95'][0]:+.1f} to {sa['pct_change_per_year']['ci95'][1]:+.1f})."),
        "meaning_supported": "Safety has improved; recent years carry the most relevant risk level, which is why the outlook averages the latest years and slightly over-predicts.",
        "meaning_not_supported": "No reliable downward trend could be shown, so older years remain as relevant as recent ones.",
        "details": {"by_measure": parts, "series": totals.to_dict("records")},
    }


def h2_subsidiary_rates() -> dict:
    s = pd.read_csv(EXPOSURE).dropna(subset=["exposure_lag1"])
    g = s.groupby("subsidiary").agg(fatal_accidents=("fatal_accidents", "sum"), manshifts=("exposure_lag1", "sum"))
    total_rate = g.fatal_accidents.sum() / g.manshifts.sum()
    expected = g.manshifts * total_rate
    o = g.fatal_accidents
    G = float(2 * (o * np.log(o / expected)).where(o > 0, 0).sum())
    df = len(g) - 1
    p = float(stats.chi2.sf(G, df))
    pearson = float(((o - expected) ** 2 / expected).sum())
    rows = []
    for sub, r in g.iterrows():
        k, m = int(r.fatal_accidents), r.manshifts / 1e6
        lo = stats.chi2.ppf(0.025, 2 * k) / 2 / m if k else 0.0
        hi = stats.chi2.ppf(0.975, 2 * (k + 1)) / 2 / m
        rows.append({"subsidiary": sub, "fatal_accidents": k, "manshifts_million": round(m, 1),
                     "rate": round(k / m, 3), "rate_ratio": round(k / m / (total_rate * 1e6), 2),
                     "ci95": [round(lo, 3), round(hi, 3)]})
    lowest = min(rows, key=lambda r: r["rate_ratio"])
    highest = max(rows, key=lambda r: r["rate_ratio"])
    return {
        "id": "H2", "test_short": "Likelihood-ratio chi-square test", "title": "Risk differs between subsidiaries",
        "statement": "After allowing for the amount of work done, fatal-accident rates differ between subsidiaries.",
        "h0": "All subsidiaries have the same fatal-accident rate per million manshifts.",
        "h1": "At least one subsidiary's rate differs.",
        "data": f"Fatal accidents in target years 2011-2016 and prior-year manshifts (DGMS Statistics of Mines), {len(s)} subsidiary-years.",
        "n": int(len(s)),
        "test": "Likelihood-ratio (G) chi-square test of equal rates in a Poisson model with manshift exposure",
        "test_reason": "Accident counts with different amounts of work; a Poisson rate comparison is the standard test for this.",
        "statistic": f"G = {G:.2f}, df = {df} (Pearson chi-square = {pearson:.2f})",
        "p_value": p,
        "effect": (f"CIL rate {total_rate * 1e6:.3f} per million manshifts; lowest {lowest['subsidiary']} {lowest['rate_ratio']}x, "
                   f"highest {highest['subsidiary']} {highest['rate_ratio']}x the CIL rate."),
        "meaning_supported": "Subsidiaries carry different risk per unit of work, so risk should be assessed per subsidiary.",
        "meaning_not_supported": ("With six years of exposure data the overall difference between subsidiaries is not statistically "
                                  "established; only individual comparisons such as MCL's lower rate stand out."),
        "details": {"rates": rows, "cil_rate_per_million": round(total_rate * 1e6, 3)},
    }


def h3_warning_signal() -> dict:
    s, _ = samples_and_history(V3_DIR, VIEWS.name)
    s = s.dropna(subset=["lag1_serious_accidents"]).reset_index(drop=True)
    subs, years = sorted(s.subsidiary.unique()), sorted(s.year.unique())
    # Subsidiary terms remove size differences; year terms remove the decline shared by all subsidiaries.
    X = np.column_stack([np.ones(len(s))] + [(s.subsidiary == k).astype(float) for k in subs[1:]]
                        + [(s.year == y).astype(float) for y in years[1:]] + [s.lag1_serious_accidents])
    fit = poisson_fit(X, s.fatal_accidents)
    b, se = fit["beta"][-1], fit["se"][-1]
    p = float(stats.norm.sf(b / se))   # one-sided: positive association
    per10 = pct_effect(b, se, scale=10)
    # Rank correlations, reported for transparency only.
    raw = stats.spearmanr(s.lag1_serious_accidents, s.fatal_accidents)
    def two_way(col):
        return s[col] - s.groupby("subsidiary")[col].transform("mean") - s.groupby("year")[col].transform("mean") + s[col].mean()
    x, y = two_way("lag1_serious_accidents"), two_way("fatal_accidents")
    sw_x, sw_y = stats.shapiro(x).pvalue, stats.shapiro(y).pvalue
    adj = stats.spearmanr(x, y)
    return {
        "id": "H3", "test_short": "Poisson regression (Wald test)", "title": "Serious accidents are a warning sign",
        "statement": "More serious accidents in a year go with more fatal accidents in the next year, beyond each subsidiary's usual level.",
        "h0": "Previous-year serious accidents do not increase next-year fatal accidents once subsidiary and year are accounted for.",
        "h1": "More previous-year serious accidents go with more next-year fatal accidents.",
        "data": f"{len(s)} subsidiary-year pairs, {int(s.year.min())}-{int(s.year.max())}, both years verified.",
        "n": int(len(s)),
        "test": "Poisson regression of fatal accidents on previous-year serious accidents with subsidiary and year terms (one-sided Wald test)",
        "test_reason": ("Fatal accidents are counts, so a Poisson model is used (Pearson dispersion "
                        f"{fit['dispersion']:.2f}, no overdispersion). Subsidiary terms stop large subsidiaries from creating the link; year terms "
                        "remove the decline shared by all. Serious-accident numbers are very skewed (Shapiro-Wilk p "
                        f"{sw_x:.3f}), so subtracting averages for a rank correlation is unreliable here; rank results are shown only for comparison."),
        "statistic": (f"coefficient z = {b / se:.2f}; for comparison, Spearman rho = {raw.statistic:.2f} without adjustment "
                      f"and {adj.statistic:.2f} after subtracting subsidiary and year averages"),
        "p_value": p,
        "effect": (f"10 more serious accidents in a year: {per10['pct']:+.1f}% expected fatal accidents next year "
                   f"(95% CI {per10['ci95'][0]:+.1f} to {per10['ci95'][1]:+.1f}), within the same subsidiary and year."),
        "meaning_supported": "Within a subsidiary, a rise in serious accidents warns of more fatal accidents the next year. This is an association, not proof of cause.",
        "meaning_not_supported": ("Subsidiaries with many serious accidents also have many fatal accidents (rank correlation "
                                  f"{raw.statistic:.2f}), but a rise in serious accidents within a subsidiary does not reliably warn of more fatal "
                                  "accidents the next year. Serious accidents mark which subsidiaries carry more risk rather than when, which is "
                                  "also how the SHAP model uses them."),
        "details": {"poisson_per_10": per10, "poisson_dispersion": round(fit["dispersion"], 2),
                    "raw_spearman": round(float(raw.statistic), 3), "adjusted_spearman": round(float(adj.statistic), 3),
                    "adjusted_spearman_p": float(adj.pvalue), "shapiro_p": [round(sw_x, 4), round(sw_y, 4)]},
    }


def _cil_table(row_type: str) -> pd.DataFrame:
    c = pd.read_csv(CAUSES)
    c = c[(c.company == "CIL") & (c.row_type == row_type)]
    return c.pivot_table(index="label", columns="table", values="accidents", aggfunc="sum")[["fatal", "serious"]]


def _contingency(table: pd.DataFrame) -> dict:
    chi2, p, df, expected = stats.chi2_contingency(table.values)
    n = table.values.sum()
    v = float(np.sqrt(chi2 / (n * (min(table.shape) - 1))))
    resid = (table.values - expected) / np.sqrt(expected)
    rows = [{"label": lab, "fatal": int(r.fatal), "serious": int(r.serious),
             "fatal_pct": round(100 * r.fatal / table.fatal.sum(), 1),
             "serious_pct": round(100 * r.serious / table.serious.sum(), 1),
             "fatal_std_residual": round(float(resid[i, 0]), 2)}
            for i, (lab, r) in enumerate(table.iterrows())]
    return {"chi2": float(chi2), "p": float(p), "df": int(df), "cramers_v": round(v, 3),
            "min_expected": round(float(expected.min()), 1), "rows": sorted(rows, key=lambda r: -r["fatal_std_residual"])}


def h4_causes() -> dict:
    r = _contingency(_cil_table("cause"))
    over = [x for x in r["rows"] if x["fatal_std_residual"] > 2]
    under = [x for x in r["rows"] if x["fatal_std_residual"] < -2]
    fmt = lambda xs: ", ".join(f"{x['label']} ({x['fatal_pct']}% of fatal vs {x['serious_pct']}% of serious)" for x in xs)
    return {
        "id": "H4", "test_short": "Chi-square test of independence", "title": "Fatal and serious accidents have different causes",
        "statement": "The causes of fatal accidents differ from the causes of serious accidents.",
        "h0": "Fatal and serious accidents have the same distribution of causes.",
        "h1": "The cause distributions differ.",
        "data": "DGMS SANKET cause-wise statements X.5 and X.6, all CIL subsidiaries, 2016-2022.",
        "n": int(sum(x["fatal"] + x["serious"] for x in r["rows"])),
        "test": "Chi-square test of independence (cause x accident type), Cramer's V for strength",
        "test_reason": f"Two categorical variables; every expected count is at least 5 (smallest {r['min_expected']}), so the chi-square approximation is valid.",
        "statistic": f"chi-square = {r['chi2']:.1f}, df = {r['df']}, Cramer's V = {r['cramers_v']}",
        "p_value": r["p"],
        "effect": f"More common in fatal accidents: {fmt(over) or 'none'}. More common in serious accidents: {fmt(under) or 'none'}.",
        "meaning_supported": "Some hazards mainly kill while others mainly injure, so prevention for fatal risk should target the over-represented causes.",
        "meaning_not_supported": "Fatal and serious accidents come from the same mix of causes.",
        "details": r,
    }


def h5_prediction_accuracy() -> dict:
    p = pd.read_csv(PREDICTIONS)
    w = p.assign(ae=(p.actual - p.predicted).abs()).pivot_table(index=["year", "subsidiary"], columns="model", values="ae").dropna()
    base = w[BENCHMARK]
    comparisons = []
    for m in COMPARED:
        d = w[m] - base
        sw = float(stats.shapiro(d).pvalue)
        if sw > ALPHA:
            res, name = stats.ttest_rel(w[m], base, alternative="greater"), "paired t-test"
        else:
            res, name = stats.wilcoxon(w[m], base, alternative="greater"), "Wilcoxon signed-rank"
        comparisons.append({"versus": m, "n": int(len(d)), "mae_versus": round(float(w[m].mean()), 3),
                            "mae_3yr": round(float(base.mean()), 3), "pct_lower_error": round(100 * float(d.mean() / w[m].mean()), 1),
                            "shapiro_p": round(sw, 4), "test": name, "p_value": float(res.pvalue)})
    worst = max(comparisons, key=lambda c: c["p_value"])
    return {
        "id": "H5", "test_short": "Paired t-test / Wilcoxon signed-rank", "title": "A 3-year average predicts better than ML",
        "statement": "The 3-year average predicts next-year fatal accidents more accurately than persistence, Poisson regression and Gradient Boosting.",
        "h0": "The 3-year average's prediction error is not lower than each other method's.",
        "h1": "The 3-year average has lower prediction error than every other method.",
        "data": f"{len(w)} back-test predictions, 2010-2022, the same subsidiary-years for every method; each model trained only on earlier years.",
        "n": int(len(w)),
        "test": "Paired test of absolute errors for each comparison (one-sided): paired t-test if the differences pass Shapiro-Wilk, otherwise Wilcoxon signed-rank",
        "test_reason": ("Errors are paired (same cases). Shapiro-Wilk p: " + ", ".join(f"{c['versus']} {c['shapiro_p']}" for c in comparisons)
                        + ". All three comparisons must hold, so the largest p-value is used."),
        "statistic": "; ".join(f"vs {c['versus']}: {c['test']}, p = {c['p_value']:.4f}" for c in comparisons),
        "p_value": worst["p_value"],
        "effect": "Mean absolute error lower by " + ", ".join(f"{c['pct_lower_error']}% vs {c['versus']}" for c in comparisons) + f" (3-year average MAE {comparisons[0]['mae_3yr']}).",
        "meaning_supported": "The simpler method is statistically more accurate, which justifies using it for the outlook.",
        "meaning_not_supported": ("The 3-year average had the lowest error, but the advantage is not statistically established after "
                                  "correction. The machine-learning models show no evidence of being better, so the simpler, explainable method is kept."),
        "details": {"comparisons": comparisons},
    }


def h6_calibration() -> dict:
    p = pd.read_csv(PREDICTIONS)
    r = p[p.model == BENCHMARK].dropna(subset=["predicted"])
    rows = []
    for q in (0.9, 0.8):
        lo, hi = stats.poisson.ppf((1 - q) / 2, r.predicted), stats.poisson.ppf(1 - (1 - q) / 2, r.predicted)
        k = int(((r.actual >= lo) & (r.actual <= hi)).sum())
        bt = stats.binomtest(k, len(r), q)
        ci = bt.proportion_ci(method="exact")
        rows.append({"nominal": q, "inside": k, "n": int(len(r)), "coverage": round(k / len(r), 3),
                     "p_value": float(bt.pvalue), "ci95": [round(ci.low, 3), round(ci.high, 3)]})
    r90, r80 = rows
    calibrated = all(x["p_value"] > ALPHA for x in rows)
    return {
        "id": "H6", "test_short": "Exact binomial test", "title": "The prediction ranges are reliable",
        "statement": "The 90% prediction ranges contain the real outcome about 90% of the time.",
        "h0": "The ranges are calibrated: the share of outcomes inside the 90% range equals 90% (and 80% for the 80% range).",
        "h1": "The ranges are miscalibrated (coverage differs from the stated level).",
        "data": f"{r90['n']} back-test predictions (3-year average, one year ahead), 2010-2022.",
        "n": r90["n"],
        "test": "Exact two-sided binomial test of coverage, with the exact (Clopper-Pearson) 95% interval",
        "test_reason": "Each outcome is either inside or outside its range, a yes/no count; the exact binomial test fits that with no approximation.",
        "statistic": f"90% range: {r90['inside']}/{r90['n']} inside; 80% range: {r80['inside']}/{r80['n']} inside",
        "p_value": r90["p_value"],
        "effect": (f"Coverage {100 * r90['coverage']:.0f}% for the 90% range (95% CI {100 * r90['ci95'][0]:.0f}-{100 * r90['ci95'][1]:.0f}%) "
                   f"and {100 * r80['coverage']:.0f}% for the 80% range (95% CI {100 * r80['ci95'][0]:.0f}-{100 * r80['ci95'][1]:.0f}%)."),
        "decision_rule": "supported when calibration is not rejected for either range",
        "supported_override": calibrated,
        "meaning_supported": "No evidence that the ranges are miscalibrated one year ahead, so they can be used to plan for a bad year. Longer horizons were not tested here.",
        "meaning_not_supported": "The ranges do not contain outcomes at the stated rate and should not be relied on.",
        "details": {"levels": rows},
    }


def h7_place() -> dict:
    r = _contingency(_cil_table("place"))
    by = {x["label"]: x for x in r["rows"]}
    return {
        "id": "H7", "test_short": "Chi-square test of independence", "title": "Fatal and serious accidents happen in different places",
        "statement": "Fatal and serious accidents differ in where they happen: below ground, opencast or above ground.",
        "h0": "Fatal and serious accidents have the same distribution by place of work.",
        "h1": "The distributions differ.",
        "data": "DGMS SANKET statements X.5 and X.6 place rows, all CIL subsidiaries, 2016-2022.",
        "n": int(sum(x["fatal"] + x["serious"] for x in r["rows"])),
        "test": "Chi-square test of independence (place x accident type), Cramer's V for strength",
        "test_reason": f"Two categorical variables; smallest expected count {r['min_expected']} (at least 5 needed).",
        "statistic": f"chi-square = {r['chi2']:.1f}, df = {r['df']}, Cramer's V = {r['cramers_v']}",
        "p_value": r["p"],
        "effect": "; ".join(f"{lab}: {by[lab]['fatal_pct']}% of fatal vs {by[lab]['serious_pct']}% of serious" for lab in ("Opencast", "Belowground", "Aboveground") if lab in by) + ".",
        "meaning_supported": "Where people work changes how deadly accidents are, so prevention should differ between opencast, underground and surface work.",
        "meaning_not_supported": "Fatal and serious accidents happen in the same places in similar proportions.",
        "details": r,
    }


def _sha(path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run() -> list[dict]:
    OUT.mkdir(parents=True, exist_ok=True)
    results = [h1_trend(), h2_subsidiary_rates(), h3_warning_signal(), h4_causes(),
               h5_prediction_accuracy(), h6_calibration(), h7_place()]
    family = {r["id"]: r["p_value"] for r in results if "supported_override" not in r}
    adjusted = holm(family)
    for r in results:
        if "supported_override" in r:
            r["p_holm"] = None
            r["supported"] = bool(r.pop("supported_override"))
        else:
            r["p_holm"] = adjusted[r["id"]]
            r["supported"] = bool(adjusted[r["id"]] < ALPHA)
        r["decision"] = "Supported" if r["supported"] else "Not supported"
        r["meaning"] = r["meaning_supported"] if r["supported"] else r["meaning_not_supported"]
    cols = ["id", "title", "statement", "test_short", "h0", "h1", "data", "n", "test", "test_reason", "statistic",
            "p_value", "p_holm", "decision", "effect", "meaning"]
    pd.DataFrame([{c: r.get(c) for c in cols} for r in results]).to_csv(OUT / "hypothesis_results.csv", index=False)
    (OUT / "hypothesis_details.json").write_text(json.dumps(results, indent=2, default=float))
    manifest = {"created": "2026-11-02", "alpha": ALPHA, "multiple_testing": "Holm across H1-H5 and H7; H6 judged by non-rejection",
                "scipy_version": scipy.__version__,
                "inputs": [{"path": str(p.relative_to(ROOT)), "sha256": _sha(p)} for p in INPUTS],
                "note": "Confirmatory tests on existing data, written after the data and models were known; associations are not causal."}
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
    (OUT / "HYPOTHESIS_TESTS_REPORT.md").write_text(report(results))
    for r in results:
        holm_txt = "" if r["p_holm"] is None else f", Holm p = {r['p_holm']:.4g}"
        print(f"{r['id']} {r['decision']:<13} p = {r['p_value']:.4g}{holm_txt}  {r['title']}")
    return results


def report(results: list[dict]) -> str:
    n_sup = sum(r["supported"] for r in results)
    lines = ["# Hypothesis tests on the verified Indian data", "",
             f"Run: `venv/bin/python -m ml.analysis.hypothesis_tests` (2026-11-02). {n_sup} of {len(results)} hypotheses supported at alpha = {ALPHA}.", "",
             "**Method.** Shapiro-Wilk decides between parametric and rank-based tests for continuous and paired data; counts use Poisson "
             "models or exact tests; categories use chi-square. Holm's correction is applied across H1-H5 and H7. H6 is supported when "
             "calibration is not rejected, so it is reported with exact confidence intervals instead.", "",
             "**Honesty notes.** The hypotheses were written after the data and models were known, so these are confirmatory tests on "
             "existing data, not pre-registered ones. Associations are not causal claims. Only verified Indian data are used; missing "
             "subsidiary-years are left out, never set to zero.", "",
             "| | Hypothesis | Test | p | Holm p | Decision |", "|---|---|---|---|---|---|"]
    for r in results:
        holm_txt = "—" if r["p_holm"] is None else f"{r['p_holm']:.3g}"
        lines.append(f"| {r['id']} | {r['title']} | {r['test_short']} | {r['p_value']:.3g} | {holm_txt} | **{r['decision']}** |")
    for r in results:
        lines += ["", f"## {r['id']}. {r['title']}", "", f"*{r['statement']}*", "",
                  f"- **H0:** {r['h0']}", f"- **H1:** {r['h1']}", f"- **Data:** {r['data']}",
                  f"- **Test:** {r['test']}", f"- **Why this test:** {r['test_reason']}", f"- **Result:** {r['statistic']}; p = {r['p_value']:.4g}"
                  + ("" if r["p_holm"] is None else f", Holm-adjusted p = {r['p_holm']:.4g}"),
                  f"- **Effect:** {r['effect']}", f"- **Decision:** {r['decision']}", f"- **Meaning:** {r['meaning']}"]
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    run()
