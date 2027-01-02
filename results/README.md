# Results
Outputs of our forecasts of monthly antihistamine (`R06`) sales for one pharmacy, in units sold per month, 1 month ahead. The project notebooks create these files. All results come from our own data, never from the practice examples. The interpretation is in the main [README](../README.md#results).

## Files
| File | Created by | Contents |
|---|---|---|
| `03_baseline_validation.csv`, `03_baseline_metrics.csv` | Notebook 03 (A3.2) | Validation forecasts (origin, target month, prediction, actual, error) and MAE, RMSE and bias for seasonal naïve and naïve. |
| `04_model_validation.csv`, `04_model_metrics.csv` | Notebook 04 (A3.2) | The same for SES and AR(1); the metrics file also repeats the two baselines. |
| `05_validation_metrics.csv` | Notebook 05 (A3.3) | All four models on the same 12 validation months, with March–June shown separately. |
| `05_frozen_selection.json` | Notebook 05 (A3.3) | The frozen model choice and evaluation rules, recorded before the test months were scored. |
| `05_test_predictions.csv` | Notebook 05 (A3.3) | Test forecasts and errors for AR(1), seasonal naïve and naïve. |
| `model_comparison.csv` | Notebook 05 (A3.3) | One row per model (AR(1) selected, seasonal naïve baseline, naïve reference): validation and test MAE, RMSE and bias, plus test March–June errors. Errors in units per month. |
| `forecasts.csv` | Notebook 06 (A4.1) | The final future forecast for October 2019: origin, target month, model, role (main or comparison), forecast in units sold, and 80% interval bounds. These are future forecasts, not validation predictions. |
| `figures/` | Notebooks 01–06 | Labelled plots, listed below. |

## Evaluation periods
Every model is scored on the same months, 1 month ahead, using only data available at each forecast origin.
- **Validation:** October 2017 – September 2018 (12 forecasts). Used to compare and select models.
- **Test:** October 2018 – September 2019 (12 forecasts). Used once, after the model choice is frozen; never used for tuning.

## Figures
Each figure has a title, a labelled time axis and a y-axis in units sold per month.
- `01_training_time_plot.png`, `01_seasonal_plot.png`, `01_acf.png`, `01_stl.png`: time plot, seasonal plot, ACF and STL decomposition of monthly `R06` sales, training period (notebook 01)
- `02_log_transform.png`: training sales in units and in log units (notebook 02)
- `03_baseline_validation.png`, `04_model_validation.png`, `05_validation_comparison.png`: actual versus forecast on the validation months (notebooks 03–05)
- `05_test_forecasts.png`: actual versus forecast on the test months, for the baseline and the selected model (notebook 05)
- `06_final_forecast.png`: last 24 months of sales and the October 2019 forecast with its 80% interval (notebook 06)
