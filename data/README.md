# Data documentation
Put your permitted project data in `raw/` or document authorized retrieval. The fictional practice dataset is in the separate Learning Materials ZIP; do not include it in this repository unless the lecturer has approved a synthetic-data project.

For your own data, record: original source URL, publisher, access date, licence/permission, time span, frequency, target, units, missing values, duplicates, and processing steps. If redistribution is restricted, do not commit the data; explain how an authorized user can retrieve it. Never commit private information, credentials or restricted data.

## Dataset record (complete for your project)
- **Dataset title / provider / source URL / access date:** "Pharma sales data" (Kaggle dataset version 1, last updated 5 January 2020) / Milan Zdravković / https://www.kaggle.com/datasets/milanzdravkovic/pharma-sales-data / accessed 17 December 2026.
- **Licence or permission and retrieval steps:** CC BY-NC 4.0: non-commercial use and redistribution are allowed with credit to the author, so the original files are committed unchanged in `data/raw/`. To retrieve them again:
  1. Download from the Kaggle page (Download button), or without a Kaggle login:
     `curl -L -o pharma-sales-data.zip https://www.kaggle.com/api/v1/datasets/download/milanzdravkovic/pharma-sales-data`
  2. Unzip the four CSV files into `data/raw/` and check the MD5 checksums below.

  | File | Rows (excl. header) | One row = | MD5 |
  |---|---:|---|---|
  | `saleshourly.csv` | 50,532 | 1 hour | `90207995b09e07b7266cfd013eea3c33` |
  | `salesdaily.csv` | 2,106 | 1 day | `ae11d6456cde4b4038902fdefe9df3f2` |
  | `salesweekly.csv` | 302 | 1 week (labelled by the Sunday that ends it) | `5cf02330552fa7414c9df0a7e3e2261d` |
  | `salesmonthly.csv` | 70 | 1 month (labelled by the last day of the month) | `6cd482be4ba6511180d3b783222a223e` |

- **Origin (as described by the publisher):** about 600,000 transactions (date and time of sale, drug brand name, quantity) exported from the point-of-sale system of one individual pharmacy, 2014–2019. 57 drugs were grouped into 8 ATC classes and resampled to hourly, daily, weekly and monthly totals. The publisher states the data is "already pre-processed", including outlier detection and treatment and missing-data imputation. The pharmacy's location is not stated; closures on 7 January and 19 December suggest a country that observes Orthodox Christian holidays (unverified).
- **Time range / expected frequency / observation count:** 2 January 2014 08:00 – 8 October 2019 19:00. **Project series:** `R06` from `salesdaily.csv`, summed by calendar month = **69 complete months (January 2014 – September 2019)**. January 2014 starts on 2 January, but 1 January is a closure day every year, so the month is treated as complete. October 2019 (8 days) is excluded.
- **Column definitions and units:**
  - `datum`: timestamp. Format `M/D/YYYY` (daily, weekly), `M/D/YYYY H:MM` (hourly) or `YYYY-MM-DD` (monthly).
  - Eight drug-group columns, each giving the quantity sold in the period (units recorded by the point-of-sale system; fractional values occur and are not explained by the publisher):

    | Column | ATC group (publisher's description) | Plain meaning |
    |---|---|---|
    | `M01AB` | Anti-inflammatory and antirheumatic products, non-steroids, acetic acid derivatives | Anti-inflammatory painkillers (e.g. diclofenac) |
    | `M01AE` | Anti-inflammatory and antirheumatic products, non-steroids, propionic acid derivatives | Anti-inflammatory painkillers (e.g. ibuprofen) |
    | `N02BA` | Other analgesics and antipyretics, salicylic acid and derivatives | Aspirin-type painkillers |
    | `N02BE` | Other analgesics and antipyretics, pyrazolones and anilides | Paracetamol-type painkillers / fever reducers |
    | `N05B` | Psycholeptics, anxiolytic drugs | Anti-anxiety drugs |
    | `N05C` | Psycholeptics, hypnotics and sedatives | Sleeping pills |
    | `R03` | Drugs for obstructive airway diseases | Asthma / COPD drugs |
    | **`R06`** | **Antihistamines for systemic use** | **Allergy medicine (project target)** |

  - Daily and hourly files only: `Year`, `Month`, `Hour`, `Weekday Name`. In the daily file `Hour` holds 190, 248 or 276 (the sum of the hour numbers in that day, e.g. 0+1+…+23 = 276). It carries no meaning and is dropped.
- **Primary forecasting target and horizon:** Monthly antihistamine sales (`R06`, units sold per month); horizon 1 month ahead.
- **Duplicate timestamps, missing periods/values, unusual values and planned handling:**

  | Check (on raw files, 17 Dec 2026) | Result | Planned handling |
  |---|---|---|
  | Timestamps parse, sorted, duplicates | All files parse; sorted; no duplicate timestamps | None needed |
  | Missing calendar days (daily) | None between 2 Jan 2014 and 8 Oct 2019 | None needed |
  | Missing cells, negative values | None | None needed |
  | Consistency between files | Hourly → daily and daily → weekly sums match exactly. **Monthly file differs from daily sums in 33 of 70 months** (R06: Oct 2014, Jan 2017, Feb 2017); Jan 2017 is almost zero in the monthly file | Do not use `salesmonthly.csv`; build monthly totals from `salesdaily.csv` |
  | Publisher-imputed values | About 1 Jan – 4 Feb 2017 (long decimals such as 6.804166667) | Keep and flag in plots; state as a limitation (inside the training period) |
  | Days with zero sales in all groups | 26 days, mostly holidays (1 Jan, 7 Jan, Easter, 1 May, 19 Dec) | Real closures: keep as zeros (no effect after monthly summing beyond the real lost sales) |
  | Incomplete periods | First week (4 days), last week (2 days), last month Oct 2019 (8 days) | Use complete months only: exclude Oct 2019 |
  | Fractional units | Common in all groups | Treat sales as a continuous quantity; note as undocumented |

  Processing (notebook 02): parse `datum`; sum `R06` by calendar month; drop October 2019; save the monthly series to `data/processed/`. No values are removed or invented by us.
- **Suitability for training, validation and test; seasonal cycles if relevant:** 69 monthly observations, about 5.75 yearly cycles, which meets the guide's suggested 5+ years for monthly data. Chronological split: training January 2014 – September 2017 (45 months, about 3.75 cycles), validation October 2017 – September 2018 (12 months), test October 2018 – September 2019 (12 months). Each evaluation period covers one full seasonal cycle.
- **Reserved test dates (before modelling EDA):** October 2018 – September 2019, reserved 17 December 2026. EDA and model choices use the training period only; the test period is used once, after model selection.

Suggested history (not a grading requirement): hourly 3+ months; daily 1+ year; weekly 2+ years; monthly 5+ years. Longer history may be needed for annual seasonality or long horizons.
