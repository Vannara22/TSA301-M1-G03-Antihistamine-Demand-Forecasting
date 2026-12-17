# A3.1 — Project proposal
- **Group and team members:** Group G03 (team leader: Niem Vannara) — Niem Vannara (Vannara22), Thy Sovanrina (sovanrina-thy), Doung Rachana (doungrachana69-jpg), Bo Socheata (socheatabo62-ai), Bunthoeurn Kouy Eng (elf896846-boop)
- **Project title:** Forecasting Monthly Antihistamine Demand for a Community Pharmacy
- **Problem and intended decision-maker:** The manager of a community pharmacy decides each month how many antihistamine (ATC group R06, allergy medicine) units to order. Demand rises sharply in the spring allergy season and falls in winter. Ordering too little causes stock-outs in April–June; ordering too much ties up money and risks expired stock in winter. The decision-maker is the pharmacy manager responsible for monthly purchasing.
- **Why a forecast is useful:** Antihistamine sales follow a strong yearly pattern (in the training period the peak month averages about 4 times the lowest month), so last month's sales are a poor guide when the season turns. A forecast of next month's demand lets the manager order before the change. The forecast is actionable if its error (MAE, in units) is small compared with typical monthly sales (about 80 units in the training period) and lower than a simple seasonal naïve rule. It is one input to the order decision, not a guarantee of demand.
- **Target variable and units:** Total antihistamine (R06) sales per calendar month, in units sold per month, computed by summing `R06` in `data/raw/salesdaily.csv`. Units are quantities recorded by the pharmacy's point-of-sale system; some values are fractional (probably part-packs; not documented by the publisher).
- **Time index and frequency:** Calendar month; monthly. 69 complete months: January 2014 – September 2019.
- **Forecast horizon (periods and meaning):** 1 month ahead (h = 1). At the end of each month a forecast is issued for the next calendar month, matching a monthly ordering cycle.
- **Dataset source, licence, time span, observation count:** Kaggle "Pharma sales data" by Milan Zdravković, version 1 (https://www.kaggle.com/datasets/milanzdravkovic/pharma-sales-data), licence CC BY-NC 4.0, accessed 17 December 2026. Built by the publisher from about 600,000 point-of-sale transactions of one pharmacy (57 drugs in 8 ATC groups), 2 January 2014 – 8 October 2019. Files: hourly (50,532 rows), daily (2,106), weekly (302), monthly (70). We use the daily file aggregated to 69 complete months. Full record: [data/README.md](../data/README.md).
- **Data quality checks and initial plot(s):** Checks on the raw files (17 Dec 2026):
  - The daily file has no missing calendar days, no duplicate dates and no negative values.
  - The hourly, daily and weekly files are consistent (hourly sums equal daily values on all 2,106 days; daily sums equal weekly values in all 302 weeks).
  - `salesmonthly.csv` does **not** match the daily file in 33 of 70 months (for R06: October 2014, January 2017, February 2017) and shows January 2017 as almost zero. We therefore build monthly totals from the daily file and do not use the publisher's monthly file.
  - About 1 January – 4 February 2017 contains values imputed by the publisher (long decimals such as 6.804166667); these are flagged, not removed.
  - 26 days have zero sales in every group, mostly public or religious holidays (1 Jan, 7 Jan, Easter, 1 May, 19 Dec): the pharmacy was closed, so these are kept as real zeros.
  - October 2019 has only 8 days of data and is excluded as an incomplete month.
  - A time plot with labelled axes and units, a seasonal plot and an ACF of the training period are in `notebooks/project/01_data_exploration.ipynb` (in progress).
- **Initial observations and risks:** Training period only (January 2014 – September 2017, 45 months):
  - Mean 82 units/month (minimum 33, maximum 162).
  - Clear yearly seasonality: highest in May (average about 146 units), lowest in December (about 37 units).
  - The yearly level is fairly stable: February–September totals were 783, 862 and 782 units in 2015, 2016 and 2017.
  - A rough check inside the training period shows "same month last year" errs less than "last month" (MAE about 19 vs 24 units), which supports a seasonal baseline.
  - Risks: only about 3.75 seasonal cycles in training; the publisher's preprocessing (outlier treatment and imputation) cannot be verified because the raw transactions are not available; one pharmacy only and its location is not stated, so results may not generalise; fractional units are undocumented; another group may register the same dataset.
- **Tentative baseline and model candidates (revise as you learn):**
  - Baseline: seasonal naïve (same month last year); naïve (last month) for reference.
  - Taught model for A3.2: simple exponential smoothing and/or an AR model on a suitably transformed series (for example, the seasonally differenced series), compared with the baseline on the same validation months. SES is expected to struggle with strong seasonality; we will report this rather than hide it.
  - After SARIMA is taught: SARIMA with seasonal period 12, if ACF and seasonal evidence support it.
  - Metrics: MAE and RMSE in units/month, on identical forecast months for every model.
- **Team roles and next steps:**

  | Area | Responsible member |
  |---|---|
  | Data checks and EDA (notebooks 01–02, `data/README.md`) | [to assign] |
  | Baseline forecasting (notebook 03) | [to assign] |
  | Model implementation (notebook 04) | [to assign] |
  | Evaluation and comparison (notebook 05) | [to assign] |
  | Final forecast, README and presentation (notebook 06, `docs/`) | [to assign] |
  | Repository, reviews and contribution log (`docs/team_contributions.md`) | [to assign] |

  Next steps: 17 Dec — register the preferred and alternative topics and check for duplicates. 18 Dec — confirm approval, assign roles and record them in `docs/team_contributions.md`. 18–21 Dec — complete notebook 01 (checks and plots on training data only), finish the README, and submit A3.1 on 21 Dec.
- **Repository URL:** https://github.com/Vannara22/tsa-final

## Topic registration (17 Dec)
- **Preferred topic and category:** Monthly antihistamine (R06) demand forecasting for a community pharmacy — Public services and health. If that category is full, register it under Retail and e-commerce (product demand).
- **Preferred dataset link:** https://www.kaggle.com/datasets/milanzdravkovic/pharma-sales-data
- **Alternative topic, category and dataset link:** Monthly patient-count forecasting for one hospital medical-product series — Public services and health — https://zenodo.org/records/4656014 (Monash Hospital dataset, CC BY 4.0). This was our originally registered and approved topic; the lecturer asked us to select a specific patient-count series or justify aggregation, and to focus the decision on hospital resource planning.
- **Target / frequency / horizon / intended decision for each:**
  - Preferred: R06 units sold per month / monthly / 1 month ahead / how many antihistamine units the pharmacy orders for next month.
  - Alternative: patients per month for one series, chosen by a fixed rule before any EDA (for example, the series with the highest mean count) / monthly / 1 month ahead / monthly stock planning for that product.
- **Duplicate check (registration list):** Category capacity for Public services and health showed "Available" on 17 Dec 2026. [Confirm no other group lists this Kaggle dataset.]
- **Approval status:** The original preferred topic (Monash hospital patient counts) was Approved. On 17 Dec 2026 we requested a change to the pharmacy antihistamine topic — Pending lecturer re-approval.
- **Final test dates reserved before model-selection EDA:** Test = October 2018 – September 2019 (12 months), reserved 17 Dec 2026. Validation = October 2017 – September 2018 (12 months). Training = January 2014 – September 2017 (45 months). October 2019 excluded (incomplete).

## Topic suggestions (Guide v9)
| Category | Example targets |
|---|---|
| Agricultural markets | Rice, cassava, pepper or vegetable prices |
| Crop production | Harvest volume or crop yield |
| Weather and climate | Temperature, rainfall, humidity |
| Smart farming and irrigation | Soil moisture, irrigation demand, greenhouse temperature |
| Energy | Electricity demand, solar generation, building power |
| Water resources | Water consumption, river level, reservoir inflow |
| Retail and e-commerce | Sales, demand, order volume |
| Transportation | Traffic counts, bus ridership, passenger volume |
| Environment | PM2.5, air quality index, waste collection |
| Tourism and hospitality | Visitor arrivals, hotel occupancy |
| Finance and economics | Exchange rates, inflation index, commodity prices |
| Public services and health | Permitted aggregate clinic visits or service demand |

Other suitable topics are welcome. Maximum two groups per category; no substantially identical dataset, target and objective combinations. Submit preferred and alternative topics by 17 Dec via the lecturer-announced registration channel. Target approval: 18 Dec. Pending groups may inspect data and set up GitHub, but should not finalize topic or models until approval. If still pending at A3.1, submit the best candidate and flag its status.
