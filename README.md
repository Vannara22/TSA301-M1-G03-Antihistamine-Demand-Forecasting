# TSA301 — Forecasting Monthly Antihistamine Demand for a Community Pharmacy

DSE Year 3 — M1 | Group G03

## Project overview
A community pharmacy manager must decide each month how many antihistamine (allergy medicine, ATC group R06) units to order. Demand rises sharply in the spring allergy season and falls in winter: ordering too little causes stock-outs in April–June, and ordering too much ties up money and risks expired stock in winter. Our objective is to forecast next month's antihistamine sales from almost six years (69 months) of the pharmacy's sales history, so the manager can order before the season turns. The forecast is one input to the order decision, not a guarantee of demand. Full proposal: [docs/project_proposal.md](docs/project_proposal.md).

## Team Members
| Name | GitHub username | Primary responsibility |
|---|---|---|
| Niem Vannara (team leader) | Vannara22 | Evaluation and final forecast |
| Thy Sovanrina | sovanrina-thy | Data and EDA |
| Doung Rachana | doungrachana69-jpg | Validation and model selection |
| Bo Socheata | socheatabo62-ai | Models |
| Bunthoeurn Kouy Eng | elf896846-boop | Baseline and figures |

## Data and forecasting task
- **Source, licence and access date:** Kaggle "Pharma sales data" by Milan Zdravković, version 1 ([link](https://www.kaggle.com/datasets/milanzdravkovic/pharma-sales-data)), CC BY-NC 4.0, accessed 17 December 2026. Built by the publisher from about 600,000 point-of-sale transactions of one pharmacy (57 drugs in 8 ATC groups), 2 January 2014 – 8 October 2019. The original files are in `data/raw/`; full record and retrieval steps: [data/README.md](data/README.md).
- **Time index, units and frequency:** Calendar month; units sold per month; monthly. 69 complete months (January 2014 – September 2019), built by summing `salesdaily.csv`.
- **Target variable:** Monthly antihistamine sales, column `R06` (units sold per month).
- **Forecast horizon (number of periods):** 1 month ahead (h = 1); a new forecast is issued at the end of each month for the next month.
- **Expected use of forecast:** Monthly antihistamine order quantity for the pharmacy: enough stock for the April–June allergy season without overstocking in winter.
- **Data quality and limitations:**
  - No missing days, duplicate dates or negative values in the daily file.
  - The publisher's `salesmonthly.csv` does not match the daily file (33 of 70 months differ), so we build monthly totals from the daily file instead.
  - About 1 January – 4 February 2017 contains values imputed by the publisher; we keep and flag them.
  - Holiday closures appear as real zero-sales days.
  - October 2019 is incomplete and excluded.
  - The publisher's outlier treatment and imputation cannot be verified, because the raw transactions are not available.
  - The data covers one pharmacy whose location is not stated, so results may not generalise.

## Methodology
- **Chronological split (reserved 17 December 2026, before modelling EDA):** training January 2014 – September 2017 (45 months), validation October 2017 – September 2018 (12 months), test October 2018 – September 2019 (12 months). Observations are never shuffled.
- **EDA (notebook 01):** data checks, a labelled time plot, a seasonal plot and an ACF, using the training period only.
- **Preprocessing (notebook 02):** parse dates, sum `R06` by calendar month, drop the incomplete October 2019, and save the series to `data/processed/`. No observations are removed or invented by us.
- **Baseline (notebook 03):** seasonal naïve (same month last year); naïve (last month) for reference.
- **Taught models (notebook 04):** simple exponential smoothing (SES) and autoregressive (AR) models on the seasonal difference (this month minus the same month last year). SES, AR(1) and AR(2) were tried with and without a log transform, using rolling one-month forecasts inside the training period only (January 2016 – September 2017). SES and AR(1), both without the log, had the lowest RMSE in their groups and went on to validation. SARIMA was not tested; it is listed as future work.
- **Evaluation (notebook 05):** MAE and RMSE in units/month on identical forecast months for every model, using only data available at each forecast origin. A model replaces the baseline only if both its validation MAE and RMSE are lower. The choice was frozen in `results/05_frozen_selection.json` and the tag `model-freeze` before the test months were scored.
- **Final forecast (notebook 06):** forecast of October 2019 from all 69 months, with an 80% interval taken from our past forecast errors.

## Results
Every model is scored on the same forecast months, 1 month ahead, using only data available at each forecast origin: validation October 2017 – September 2018, test October 2018 – September 2019. Errors are in units per month.

| Model | Validation MAE | Validation RMSE | Test MAE | Test RMSE |
|---|---:|---:|---:|---:|
| Seasonal naïve — baseline (same month last year) | 26.4 | 33.9 | 27.6 | 37.8 |
| Naïve — reference (last month) | 27.9 | 45.0 | 27.4 | 37.8 |
| SES on the seasonal difference | 24.4 | 34.2 | not scored | not scored |
| AR(1) on the seasonal difference — selected on validation | 26.1 | 32.8 | 29.7 | 38.6 |

The model was selected on validation only, and the test months were scored after that choice was frozen. SES was not selected, so it has no test score. Full tables: [model_comparison.csv](results/model_comparison.csv) and [05_validation_metrics.csv](results/05_validation_metrics.csv).

**What the results show:**
- **Validation:** AR(1) was the only model with both a lower MAE and a lower RMSE than the baseline, but the gain was small (0.3 units of MAE, about 1%). SES had the lowest MAE, but a higher RMSE than the baseline.
- **Test:** the gain did not hold. AR(1) was worse than seasonal naïve on both MAE (29.7 against 27.6) and RMSE (38.6 against 37.8). Before opening the test we had decided that, in this case, "same month last year" is the safer rule for the manager.
- **Why not naïve?** It has the lowest test MAE (27.4), but by far the worst validation RMSE (45.0). Switching to it now would mean choosing a model from the test result. Going back to seasonal naïve is different, because we wrote that rule before opening the test.
- **Spring is the hard part:** the March–June test MAE is 53.7 units for seasonal naïve and 59.0 for AR(1), about twice the error of the whole year, because the start and size of the allergy season change from year to year.
- **Limits:** there are only 12 validation and 12 test months, each with one spring, so one unusual season can decide the ranking.

![Validation: actual sales and forecasts of all four models](results/figures/05_validation_comparison.png)

![Test: actual sales and forecasts of seasonal naïve and AR(1)](results/figures/05_test_forecasts.png)

## Final forecast and decision support
At the end of September 2019, our forecast of antihistamine sales for **October 2019** (the first month after the data) is:

| Forecast | Units | 80% interval |
|---|---:|---:|
| **Seasonal naïve — main forecast** | **76.9** | 59.2 – 125.7 |
| AR(1) — comparison | 85.4 | 50.1 – 125.4 |

**Why seasonal naïve is the main forecast:** AR(1) was selected on validation but did worse than seasonal naïve on the test. We had decided before opening the test that the simple rule would then be the safer choice. AR(1) is shown beside it, refitted on all 69 months.

**How the manager can use it:** start from about 77 units, add a safety buffer, and subtract the stock on hand. If running out is worse than having extra stock, plan closer to the upper end of the interval.

**Uncertainty and limitations:**
- The interval comes from the errors of our 24 past one-month-ahead forecasts (12 validation and 12 test months). 24 errors are few, so it is approximate.
- It includes the large spring errors, so it may be too wide for October. It reaches further up than down because past forecasts were too low by about 10 units on average.
- Seasonal naïve depends on one value, October 2018. If that month was unusual, the forecast is too.
- The data has no weather, pollen, price or stock information, and covers one pharmacy. The 8 recorded days of October 2019 are not used for fitting or scoring.

![Last 24 months of sales and the October 2019 forecast with its 80% interval](results/figures/06_final_forecast.png)

The values are saved in [forecasts.csv](results/forecasts.csv).

## Repository setup and reproduction
Repository: https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting

1. Clone the repository and go into it:
   `git clone https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting.git` then `cd TSA301-M1-G03-Antihistamine-Demand-Forecasting`
2. Install the packages from the repository root: `python -m pip install -r requirements.txt`. `requirements.txt` lists the exact versions we used to run notebooks 01–06, on Python 3.13. They need Python 3.11 or newer.
3. Data: the original Kaggle files are already in `data/raw/` (CC BY-NC 4.0 allows non-commercial redistribution with credit). To download and check them again, follow [data/README.md](data/README.md).
4. Run `jupyter notebook` and run the notebooks in `notebooks/project/` in order, 01 to 06 (see [Notebooks and run order](#notebooks-and-run-order)). Notebook 02 writes the monthly series to `data/processed/`; later notebooks read it from there and write outputs to `results/`.
5. Google Colab: follow [docs/getting_started.md](docs/getting_started.md), using a ZIP of this repository (GitHub → Code → Download ZIP) and the folder path `/content/TSA301-M1-G03-Antihistamine-Demand-Forecasting-main`.

## Contributions
See [team contributions](docs/team_contributions.md). How we work on GitHub (branches, pull requests and tags): [CONTRIBUTING.md](CONTRIBUTING.md).

## References and AI use
- **Data:** Zdravković, M. (2020). *Pharma sales data* [Dataset, version 1]. Kaggle. https://www.kaggle.com/datasets/milanzdravkovic/pharma-sales-data. Licence: CC BY-NC 4.0.
- **Drug classification:** WHO Collaborating Centre for Drug Statistics Methodology. *ATC/DDD Index* (Anatomical Therapeutic Chemical classification). https://atcddd.fhi.no/atc_ddd_index/
- **Methods:** Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. https://otexts.com/fpp3/
- **AI assistance:** an AI assistant was used to draft parts of the documentation, to help write and clean up code and explanations in the notebooks, and to re-run the notebooks and check that the saved results match. Work drafted with AI assistance is marked in the [contribution log](docs/team_contributions.md). The team is responsible for all code, results and conclusions.

## Topic registration — 17 December 2026
Registered in the [M1 topic registration sheet](https://docs.google.com/spreadsheets/d/1nCiRvq373auDJNWjH5SGfOTTSDHQ-sJhOquAo9HRmwk/edit), category Public services and health.
- **Preferred topic:** Monthly antihistamine (R06) demand for a community pharmacy. Dataset: [Kaggle Pharma sales data](https://www.kaggle.com/datasets/milanzdravkovic/pharma-sales-data). Target R06 units sold per month, monthly, 1 month ahead. Decision: how many antihistamine units to order for next month.
- **Alternative topic:** Monthly patient counts for one hospital medical-product series. Dataset: [Monash Hospital dataset](https://zenodo.org/records/4656014) (CC BY 4.0). Monthly, 1 month ahead. Decision: monthly stock planning for that product. This was our originally registered and approved topic.
- **Status:** **Approved.** On 17 December 2026 we asked the lecturer to change our approved hospital topic to the pharmacy topic, and the lecturer approved the change.

Full registration record: [docs/project_proposal.md](docs/project_proposal.md#topic-registration-17-dec).

## Project schedule (M1)
Guide released 15 December 2026. Regular class: Monday 07:00–11:00. Consultation sessions on Monday 21 and 28 December follow lecturer announcements.

| Dates | Checkpoint | What we deliver |
|---|---|---|
| 17 Dec | Topic registration (ungraded) | Preferred and alternative topics registered; test dates reserved |
| 15–21 Dec | A3.1 | Proposal, data documentation, notebook 01 (data checks and EDA on the training period), team roles and this README |
| 22–25 Dec | A3.2 | Notebooks 02–04: monthly series, seasonal naïve and naïve baselines, SES and AR, preliminary validation MAE/RMSE |
| 26–30 Dec | A3.3 | Notebook 05: full validation comparison, frozen model choice, one-time test evaluation, limitations |
| 4 Jan 2027 | A4.1 / A4.2 | Notebook 06: October 2019 forecast, final README, `docs/presentation.pdf`, individual defence |

### Notebooks and run order
All notebooks are in `notebooks/project/` and are run in this order.

| Notebook | What it does | Checkpoint |
|---|---|---|
| `01_data_exploration.ipynb` | Data checks, labelled time plot, seasonal plot and ACF (training period only) | A3.1 |
| `02_data_preparation.ipynb` | Sum daily `R06` by calendar month, drop October 2019, save to `data/processed/` | A3.2 |
| `03_baseline_forecasting.ipynb` | Seasonal naïve (baseline) and naïve (reference) forecasts for the validation months | A3.2 |
| `04_model_implementation.ipynb` | SES and AR on the seasonal difference; settings chosen on training data only | A3.2 |
| `05_model_evaluation.ipynb` | MAE/RMSE comparison, model selection on validation, one-time test evaluation | A3.3 |
| `06_final_forecast.ipynb` | Forecast October 2019 from all 69 months: seasonal naïve (main) and AR(1) (comparison), with an 80% interval | A4.1 / A4.2 |

Outputs: model comparison table `results/model_comparison.csv`, final forecast `results/forecasts.csv`, figures in `results/figures/`, presentation slides `docs/presentation.pdf`. The separate TSA301 Learning Materials (fictional practice data) are not part of this repository.

### Checkpoint submissions
Each checkpoint is submitted as the repository link plus a dated commit or tag, through the channel the lecturer announces. Rubric descriptors: [docs/assessment_rubrics.md](docs/assessment_rubrics.md).

| Checkpoint | Commit or tag | Date submitted |
|---|---|---|
| A3.1 | Tag [`a3.1`](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/tree/a3.1) (commit `fab9c7c`) | 2026-12-21 |
| A3.2 | Tag [`a3.2`](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/tree/a3.2) (commit `0081c62`) | 2026-12-29 |
| A3.3 | Tag [`a3.3`](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/tree/a3.3) (commit `b92e86d`) | 2026-12-30 (validation and model choice), 2027-01-02 (test evaluation) |
| A4.1 / A4.2 | | |

The lecturer checks this repository directly, so the A3.2 and A3.3 dates are the days the work was merged into `main`.

## Assessment summary
| Assessment | Mode | Course-grade weight | Deadline |
|---|---|---:|---|
| A3.1 — Problem and data suitability | Group | 5% | 21 Dec 2026 |
| A3.2 — Baseline and models | Group | 5% | 25 Dec 2026 |
| A3.3 — Validation and evaluation | Group | 5% | 30 Dec 2026 |
| A4.1 — Final forecasting portfolio | Group | 20% | 4 Jan 2027 |
| A4.2 — Individual defence | Individual | 10% | 4 Jan 2027 |
| **Project-related total** | | **45%** | |

The team presentation and GitHub repository are evidence within the existing assessment criteria, not separately weighted assessments. Deployment is optional and ungraded. The final written examination (15%) is separate; planned for 11 January 2027, subject to the official university timetable. No other course assessment is changed.
