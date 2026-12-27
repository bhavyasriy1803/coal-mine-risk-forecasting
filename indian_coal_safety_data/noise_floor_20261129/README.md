# Noise floor of the fatal-accident back-test (2026-11-29)

Answers the question "why is the error not near 0?".

Accident counts are random (Poisson). Even a model that knew each subsidiary-year's true
expected count exactly would still miss, on average, by E|X - median(X)| for a Poisson X.
Averaged over the same 100 back-test cases (2010-2022):

| Quantity | Value |
|---|---|
| Mean actual fatal accidents per subsidiary-year | 5.76 |
| MAE of the selected 3-year average | 2.173 (37.7% of the mean) |
| Noise floor, mu from the 3-year prediction | 1.891 |
| Noise floor, mu from centred actuals (oracle) | 1.768 |
| Gap above the floor | 0.28 - 0.41 accidents |

Conclusion: about 1.8 of the 2.17 error is unavoidable chance variation. No model (including
LSTM) can go below the floor; the 3-year average is within about 0.3-0.4 accidents of it.

Inputs (read only): evaluation_v3_20261028/A_v3_lagFA_2010_2022_predictions.csv,
fatal_accident_target_table_v3_20261028/fatal_accident_target_table.csv.
Run: `venv/bin/python indian_coal_safety_data/noise_floor_20261129/noise_floor.py`
(writes only into this folder).
