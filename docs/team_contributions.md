# Team contributions
Group G03's record of who did what, with evidence. Each member adds a row for every piece of work, linked to a commit, pull request or notebook.

## Roles
| Area | Responsible member |
|---|---|
| Data checks and EDA (notebooks 01–02, `data/README.md`) | Thy Sovanrina |
| Baseline forecasting and figures (notebook 03, `results/figures/`) | Bunthoeurn Kouy Eng |
| Model implementation (notebook 04) | Bo Socheata |
| Evaluation and comparison (notebook 05) | Doung Rachana (validation and model freeze), Niem Vannara (test evaluation) |
| Final forecast (notebook 06) | Niem Vannara |

Members: Niem Vannara (team leader, Vannara22), Thy Sovanrina (sovanrina-thy), Doung Rachana (doungrachana69-jpg), Bo Socheata (socheatabo62-ai), Bunthoeurn Kouy Eng (elf896846-boop).

## Contribution log
| Date | Member | Task and outcome | Evidence link | Next step |
|---|---|---|---|---|
| 2026-12-17 | Niem Vannara | Created the GitHub repository and uploaded the course scaffold | [commit bdc4ff5](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/commit/bdc4ff5) | Add data and proposal |
| 2026-12-17 | Niem Vannara | Added the Kaggle pharma sales data to `data/raw/`; filled in the proposal, data README and project README (drafted with AI assistance) | [PR #1](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/1) | Assign roles; complete notebook 01 |
| 2026-12-21 | Niem Vannara | Extended `.gitignore` | [PR #2](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/2) | — |
| 2026-12-21 | Niem Vannara | Updated the three READMEs, the proposal and this log to match our project (drafted with AI assistance) | [PR #3](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/3) | Submit A3.1 |
| 2026-12-21 | Thy Sovanrina | Completed notebook 01: data quality checks, monthly `R06` series (69 months), chronological train/validation/test split, and training-period EDA with three labelled figures in `results/figures/` (time plot, seasonal plot, ACF) | [PR #4](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/4) | Notebook 02 (A3.2) |
| 2026-12-21 | Niem Vannara | Recorded notebook 01 in this log and the proposal; tagged `a3.1` (A3.1 submission) and recorded it in the README (drafted with AI assistance) | [PR #5](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/5), [PR #7](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/7), [PR #8](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/8) | — |
| 2026-12-21 | Niem Vannara | Wrote the team GitHub rules (`CONTRIBUTING.md`, `CLAUDE.md`) and turned on GitHub rules: no direct pushes to `main`, tags by the team leader only (drafted with AI assistance) | [PR #9](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/9) | Team works through branches and pull requests |
| 2026-12-21 | Doung Rachana | Early draft of notebook 05 (validation comparison and model freeze), made before notebooks 02–04 existed; closed without merging | [PR #6](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/6) | Redo after A3.2 (done in PR #17) |
| 2026-12-27 | Thy Sovanrina | Completed notebook 02: reusable preparation functions in `src/prepare_data.py`; monthly training and validation series saved to `data/processed/r06_monthly_train_valid.csv` (test months kept out); log-transform check | [PR #10](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/10) | Baseline (notebook 03) |
| 2026-12-28 | Thy Sovanrina | Improved notebooks 01–02: flagged all publisher-filled days, showed closed days for the training period only, simplified the explanations | [PR #11](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/11), [PR #12](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/12), [PR #13](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/13) | — |
| 2026-12-28 | Bunthoeurn Kouy Eng | Completed notebook 03: seasonal naïve baseline and naïve reference for the 12 validation months, MAE/RMSE and validation plot | [PR #14](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/14) | Models (notebook 04) |
| 2026-12-29 | Bo Socheata | Completed notebook 04: SES and AR on the seasonal difference, settings chosen on training data only, leakage check, validation forecasts and metrics. First opened as [PR #15](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/15); merged through PR #16, which Niem Vannara opened with Bo's commit | [PR #16](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/16) | Evaluation (notebook 05) |
| 2026-12-30 | Doung Rachana | Notebook 05: fair comparison of all models on the same validation months, selection rule, frozen record `results/05_frozen_selection.json`, and a test section that opens only after the `model-freeze` tag | [PR #17](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/17) | Team leader creates the `model-freeze` tag |
| 2027-01-02 | Niem Vannara | Created the `model-freeze` tag; scored the test months once and wrote the interpretation in notebook 05 (AR(1) did not beat seasonal naïve: test MAE 29.7 against 27.6); tagged `a3.3` (drafted with AI assistance) | [PR #18](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/18) | Final forecast (notebook 06) |
| 2027-01-02 | Niem Vannara | Cleaned up notebooks 01–06: project descriptions in the title cells, removed a duplicate cell in notebook 04 (results unchanged) (drafted with AI assistance) | [PR #19](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/19) | — |
| 2027-01-02 | Niem Vannara | Added PRs #5–19 to this log | [PR #20](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/20) | — |
| 2027-01-02 | Niem Vannara | Completed notebook 06: October 2019 forecast of 76.9 units (80% interval 59.2–125.7) with seasonal naïve, and AR(1) for comparison; cleaned up notebooks 03–05 and re-ran 01–05 (results unchanged); completed the README results and final forecast; pinned package versions (drafted with AI assistance) | [PR #21](https://github.com/Vannara22/TSA301-M1-G03-Antihistamine-Demand-Forecasting/pull/21) | Presentation slides; tag `a4.1` |
