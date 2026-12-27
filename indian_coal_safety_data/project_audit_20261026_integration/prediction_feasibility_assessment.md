# Prediction feasibility by aggregation level

## Company/subsidiary next-year fatal-accident counts

**Candidate:** predict `fatal_accidents` in calendar year *t+1* for a CIL subsidiary, from information demonstrably available by a documented forecast origin.

**Unit and rows:** eight subsidiaries, excluding CIL aggregate. B supplies 27 year labels (1999–2025) per subsidiary: 216 subsidiary-year rows total. Full-year candidate labels 1999–2023 are at most 200 (25×8). Fatal-accident values are nonblank in all 200. The separate 2000–2016 panel contributes 136 subsidiary rows with all four count measures. These 136 observations are not independent of B.

**Quality-adjusted evidence:** 1999 has 8 directly inspected subsidiary records; 2000–2016 has cited-table checks documented for all 136 subsidiary rows, although cross-vintage conflicts remain; 2017–2023 contributes 56 inherited subsidiary rows whose source pages are explicitly not individually rechecked. 2024–2025 contributes 16 rows with partial-period status and is held out. A conservative conflict screen for fatal accidents within 1999–2016 yields 120 subsidiary outcome rows after withholding all subsidiary labels in 2010, 2011 and 2015 (144 minus 24); this is not an approved training count and does not remove the need to verify source vintage.

**Preferred outcome over alternatives:** fatal-accident count is more consistent than fatalities (which has the 2016 ECL/CIL 26/56 vs 31/61 vintage change) and serious accidents (2005 NEC/CIL one-count mismatch, including a blank NEC serious-accident value in B). Fatal accidents still have unresolved 2010–2011 and 2015 conflicts. Counts should not be called exposure-adjusted risk.

**Features available:** only lagged subsidiary outcomes are plausibly systematic. Entity indicators are available. Production/workforce variables are incomplete or mismatched in period and grain; D has both production and workforce blank in all 155 rows, and B source-observation exposure fields are blank for all 252 rows. Feature publication dates are not consistently recorded. A lag is eligible only if that historical value had actually been published before the forecast origin.

**Forecast horizon:** one next-calendar-year step is the most defensible and auditable. Avoid multi-year forecasts until one-step forecasts outperform baselines. Define origin dates by actual publication time; “predict 2021 from 2020” is not an operational forecast if the 2020 count was released after the 2021 prediction date.

**Feasibility:** potentially feasible after verifying sources, resolving/excluding conflict years, and checking forecast-time availability. Only eight independent subsidiaries and at most 27 annual periods per entity exist; a pooled panel does not turn 216 rows into 216 independent units.

## Mine-level future safety prediction

C has 502 incident-listed mine/state/year rows in five years (103/121/114/86/78 for 2020–24). The extraction report documents visual review of all 502 records, all five measures, and annual/grand-total reconciliation; 2024 is provisional.

**Identity:** exact `(state,year,mine_name)` keys are unique in CSV, but names are not stable IDs. Ten flagged rows include documented candidate cross-year links (Jhilimili, Muraidih-Phularitand, Jamuna), an official-name mapping for Kumda, and a two-row Kalyan Khani same-year duplicate/identity candidate. Preserve original names; exact key uniqueness does not prove physical mine uniqueness.

**Population and labels:** the source report does not establish a complete operating mine-year roster or how no-accident mines are represented. All listed rows have at least one accident/injury outcome; no verified non-event controls are present. An absent mine row cannot be assigned zero.

**Exposure and features:** no consistent mine-level workforce, production, man-shifts, operating days, inspection history or other pre-period feature table was found. Star-rating records are selected fiscal-year lists and not a complete risk set.

**Feasibility:** not supported for mine-level future-risk prediction now. It becomes assessable only after an official annual at-risk roster, stable mine IDs, zero-event semantics, aligned exposure, lagged predictors and a longer verified outcome history are obtained. Five years cannot support robust temporal evaluation even if names were resolved.

## Recommended safe baselines and model gate

For company counts, compare persistence (last published subsidiary count), a 3–5-year trailing mean, and a training-only subsidiary mean. If those baselines support a useful signal after verification, consider a low-complexity Poisson or negative-binomial model with lagged counts and subsidiary effects. Evaluate MAE and a defined count deviance. No reason to presume Random Forest, XGBoost, neural nets or SHAP are necessary; explainability should be proportional to the model.

Machine learning is gated on: (1) page-level verification of 2017–2023 test labels; (2) source-vintage policy for conflicts; (3) confirmed calendar periods/status; (4) publication-time-aware lag features; (5) year-blocked backtests with all entities in a year held out together; (6) consistent improvement over simple baselines across multiple test years; and (7) target-specific exclusions/sensitivity analysis.
