# TSA301 — Forecasting Monthly Antihistamine Demand for a Community Pharmacy

DSE Year 3 — M1 | Group G03

## Project overview
A community pharmacy manager must decide each month how many antihistamine (allergy medicine, ATC group R06) units to order. Demand rises sharply in the spring allergy season and falls in winter: ordering too little causes stock-outs in April–June, and ordering too much ties up money and risks expired stock in winter. Our objective is to forecast next month's antihistamine sales from six years of the pharmacy's sales history, so the manager can order before the season turns. The forecast is one input to the order decision, not a guarantee of demand. Full proposal: [docs/project_proposal.md](docs/project_proposal.md).

## Team Members
| Name | GitHub username | Primary responsibility |
|---|---|---|
| Niem Vannara (team leader) | Vannara22 | [to assign] |
| Thy Sovanrina | sovanrina-thy | [to assign] |
| Doung Rachana | doungrachana69-jpg | [to assign] |
| Bo Socheata | socheatabo62-ai | [to assign] |
| Bunthoeurn Kouy Eng | elf896846-boop | [to assign] |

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
*Planned at A3.1; updated as the work progresses.*
- **Chronological split (reserved 17 December 2026, before modelling EDA):** training January 2014 – September 2017 (45 months), validation October 2017 – September 2018 (12 months), test October 2018 – September 2019 (12 months). Observations are never shuffled.
- **EDA (notebook 01):** data checks, a labelled time plot, a seasonal plot and an ACF, using the training period only.
- **Preprocessing (notebook 02):** parse dates, sum `R06` by calendar month, drop the incomplete October 2019, and save the series to `data/processed/`. No observations are removed or invented by us.
- **Baseline (notebook 03):** seasonal naïve (same month last year); naïve (last month) for reference.
- **Taught model (notebook 04):** simple exponential smoothing and/or an AR model on a suitably transformed series, compared with the baseline on the same validation months. SARIMA (seasonal period 12) will be added after it is taught, if the seasonal evidence supports it.
- **Evaluation (notebook 05):** MAE and RMSE in units/month on identical forecast months for every model, using only data available at each forecast origin. The test period is used once, after the model has been selected on validation.

## Results
| Model | Validation MAE | Validation RMSE | Test MAE | Test RMSE |
|---|---:|---:|---:|---:|
| Naive baseline | | | | |
| Selected model | | | | |

[Compare models using identical evaluation timestamps, horizon and information available at forecast time. Interpret the results and link to plots.]

## Final forecast and decision support
[Forecast dates, units, interpretation, assumptions, limitations and practical use.]

## Repository setup and reproduction
1. Extract the starter ZIP. Create one GitHub repository per group, named e.g. `TSA301-M1-G01-Crop-Price-Forecasting`. Upload the **contents** of the `tsa301-project` folder (not the ZIP). Include `.gitignore`. Private or public is acceptable; invite every team member and give the lecturer access. Keep restricted data and personal information out of Git.
2. Clone your repository or download and extract its ZIP. From the repository root, install the packages: `python -m pip install -r requirements.txt`.
3. Run `jupyter notebook`. Study the separately distributed TSA301 Learning Materials ZIP, then complete the assessed scaffolds in `notebooks/project/` in order. See [setup instructions](docs/getting_started.md) for local Jupyter and Colab.
4. Do not upload the separate learning package to your project repository. Complete the TODOs and reasoning prompts in the project notebooks with your own permitted dataset. The project notebooks intentionally do not contain a complete forecasting solution. You may combine or rename them if your final workflow remains clearly ordered and runnable.
5. Record exact Python/package versions, data retrieval instructions and any additional steps needed to reproduce the final results. Test the final workflow from a fresh copy of your repository.

## Contributions
See [team contributions](docs/team_contributions.md).

## References and AI use
- **Data:** Zdravković, M. (2020). *Pharma sales data* [Dataset, version 1]. Kaggle. https://www.kaggle.com/datasets/milanzdravkovic/pharma-sales-data. Licence: CC BY-NC 4.0.
- **Drug classification:** WHO Collaborating Centre for Drug Statistics Methodology. *ATC/DDD Index* (Anatomical Therapeutic Chemical classification). https://atcddd.fhi.no/atc_ddd_index/
- **Methods:** Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and Practice* (3rd ed.). OTexts. https://otexts.com/fpp3/
- **AI assistance:** Claude (Anthropic) was used to compare candidate datasets, run initial data-quality checks on the raw files and draft the proposal, data documentation and this README. The team reviewed these outputs; the data checks will be re-run and verified in `notebooks/project/01_data_exploration.ipynb`. [Team: add any other AI use and how you verified it.]

## Topic registration — 17 December 2026
Check the class registration list. Submit one preferred and one alternative topic, with category, source link, target, frequency, horizon and intended decision. Maximum two groups per category; no substantially identical dataset, target and objective combinations. First suitable proposal receives priority. Status: Pending / Approved / Revise. Target approval by 18 December. While waiting, inspect candidate data, reserve test dates and set up GitHub; do not finalize models until approval. If still pending at A3.1, submit your best candidate and flag its status. Registration adds no marks. Register in the [M1 topic registration sheet](https://docs.google.com/spreadsheets/d/1nCiRvq373auDJNWjH5SGfOTTSDHQ-sJhOquAo9HRmwk/edit). Complete both dataset links and the intended decision.

## Independent work schedule (M1)
Revised release: 15 December. Regular class: Monday 07:00-11:00. Monday consultation sessions (21, 28 December) are subject to lecturer announcements; checkpoint deadlines are listed below.
- 15–21 Dec: A3.1 — problem, data suitability, EDA, proposal and team roles.
- 22–25 Dec: A3.2 — baseline and at least one previously learned model, preliminary comparison and team progress.
- 26–30 Dec: A3.3 — validation, evaluation and interpretation.
- 4 Jan: A4.1/A4.2 — final portfolio, team presentation and individual defence.

### Separate learning materials (not assessed)
The TSA301 Learning Materials ZIP contains worked data exploration and naive examples plus a guided exponential smoothing exercise. Keep that ZIP outside your project repository.

### Assessed project scaffolds
| Notebook under `notebooks/project/` | Checkpoint |
|---|---|
| `01_data_exploration.ipynb` | A3.1 |
| `02_data_preparation.ipynb` | A3.2 |
| `03_baseline_forecasting.ipynb` | A3.2 |
| `04_model_implementation.ipynb` | A3.2 |
| `05_model_evaluation.ipynb` | A3.3 |
| `06_final_forecast.ipynb` | A4.1 / A4.2 |

Complete your own implementation and explain every choice. Guide v9 permits adapting the notebook names and layout; this scaffold uses six project notebooks and a separate learning package. No extra grading criteria apply. See [scaffold instructions](docs/scaffold_workflow.md).
The examples use fictional data; they are not your project submission. Store your actual comparison table as `results/model_comparison.csv`, final future predictions as `results/forecasts.csv`, figures under `results/figures/`, and presentation slides as `docs/presentation.pdf`. ARIMA/SARIMA are not required for A3.2. Add methods later if appropriate. Keep test data untouched until final model selection. The submission channel and deadlines follow lecturer announcements.

Full existing rubric descriptors: [docs/assessment_rubrics.md](docs/assessment_rubrics.md). Submit a repository link and dated commit/tag per checkpoint; grant lecturer access.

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
