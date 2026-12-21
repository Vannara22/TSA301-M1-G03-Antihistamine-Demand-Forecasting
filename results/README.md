# Results
Outputs of our forecasts of monthly antihistamine (`R06`) sales for one pharmacy, in units sold per month, 1 month ahead. Nothing is stored here yet: the project notebooks create these files from A3.2 onwards. All results come from our own data, never from the practice examples. The interpretation is in the main [README](../README.md#results).

## Files
| File | Created by | Contents |
|---|---|---|
| `model_comparison.csv` | Notebooks 03–05 (A3.2–A3.3) | One row per model: model name, evaluation period, horizon (1 month), validation MAE and RMSE, and test MAE and RMSE once the model choice is frozen. Errors in units per month. |
| `forecasts.csv` | Notebook 06 (A4.1) | The final future forecast: month (October 2019), forecast in units sold, and prediction interval bounds. These are future forecasts, not validation predictions. |
| `figures/` | Notebooks 01–06 | Labelled plots, listed below. |

## Evaluation periods
Every model is scored on the same months, 1 month ahead, using only data available at each forecast origin.
- **Validation:** October 2017 – September 2018 (12 forecasts). Used to compare and select models.
- **Test:** October 2018 – September 2019 (12 forecasts). Used once, after the model choice is frozen; never used for tuning.

## Planned figures
Each figure has a title, a labelled time axis and a y-axis in units sold per month.
- Time plot of monthly `R06` sales, training period (notebook 01)
- Seasonal plot and ACF, training period (notebook 01)
- Actual versus forecast on the validation months, for every model (notebooks 03–05)
- Actual versus forecast on the test months, for the baseline and the selected model (notebook 05)
- Final forecast for October 2019 with its prediction interval (notebook 06)
