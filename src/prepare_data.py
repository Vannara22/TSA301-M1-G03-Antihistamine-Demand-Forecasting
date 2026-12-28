"""Shared data preparation for notebooks 02-06.

Every notebook uses these functions, so the data is always built the same way.

    import sys
    sys.path.insert(0, str(ROOT / 'src'))
    import prepare_data as prep

    train, valid = prep.load_train_valid(ROOT)   # notebooks 03, 04, 05
    test = prep.load_test(ROOT)                  # notebook 05 only, AFTER the model choice is frozen
"""
from pathlib import Path
import hashlib

import numpy as np
import pandas as pd

# ---- Fixed settings (decided in notebook 01, 17 Dec 2026) ----
TARGET = 'R06'                        # antihistamines, units sold
DRUG_COLS = ['M01AB', 'M01AE', 'N02BA', 'N02BE', 'N05B', 'N05C', 'R03', 'R06']
RAW_FILE = 'salesdaily.csv'
RAW_MD5 = 'ae11d6456cde4b4038902fdefe9df3f2'   # same as data/README.md
DATE_FORMAT = '%m/%d/%Y'
LAST_FULL_MONTH = '2019-09'           # October 2019 has only 8 days, so it is dropped

TRAIN = ('2014-01', '2017-09')        # 45 months: models learn from this
VALID = ('2017-10', '2018-09')        # 12 months: compare models
TEST = ('2018-10', '2019-09')         # 12 months: used once, at the very end

# Block of days filled in by the publisher (data/README.md). The dates are approximate.
IMPUTED_START = '2017-01-01'
IMPUTED_END = '2017-02-04'

PREPARED_FILE = Path('data') / 'processed' / 'r06_monthly_train_valid.csv'


def load_daily(root):
    """Read the raw daily file, check it, and return it with dates as the index.

    Stops with an error if the file was changed or any date check fails.
    """
    path = Path(root) / 'data' / 'raw' / RAW_FILE
    md5 = hashlib.md5(path.read_bytes()).hexdigest()
    assert md5 == RAW_MD5, f'{RAW_FILE} is not the original download (md5 {md5})'

    daily = pd.read_csv(path)
    daily['date'] = pd.to_datetime(daily['datum'], format=DATE_FORMAT)
    daily = daily.set_index('date')[DRUG_COLS]

    all_days = pd.date_range(daily.index.min(), daily.index.max(), freq='D')
    assert daily.index.is_monotonic_increasing, 'dates are not in order'
    assert not daily.index.duplicated().any(), 'some dates are repeated'
    assert len(all_days.difference(daily.index)) == 0, 'some days are missing'
    assert daily.notna().all().all(), 'some cells are empty'
    assert (daily >= 0).all().all(), 'some sales are negative'
    return daily


def make_monthly(daily):
    """Add up daily R06 sales into calendar months and drop the incomplete last month."""
    monthly = daily[TARGET].resample('MS').sum().loc[:LAST_FULL_MONTH]
    monthly.index.freq = 'MS'
    monthly.index.name = 'month'
    monthly.name = 'units'
    return monthly


def count_imputed_days(daily):
    """Per month: how many days were probably filled in by the publisher. We only flag them.

    A day is flagged if its R06 value has more than 2 decimals (e.g. 2.083333)
    OR it is inside the filled block (about 1 Jan - 4 Feb 2017, approximate dates).
    The second rule is needed because an average can also be a short number (e.g. 2.5 or 0).
    """
    value_x100 = (daily[TARGET] * 100).round(6)
    many_decimals = (value_x100 % 1) != 0
    in_block = (daily.index >= IMPUTED_START) & (daily.index <= IMPUTED_END)
    flagged = many_decimals | in_block
    counts = flagged.resample('MS').sum().loc[:LAST_FULL_MONTH].astype(int)
    counts.index.name = 'month'
    counts.name = 'publisher_imputed_days'
    return counts


def split(monthly):
    """Split by time into train, validation and test (never randomly)."""
    train = monthly.loc[TRAIN[0]:TRAIN[1]]
    valid = monthly.loc[VALID[0]:VALID[1]]
    test = monthly.loc[TEST[0]:TEST[1]]
    assert train.index[-1] < valid.index[0] and valid.index[-1] < test.index[0]
    assert len(train) + len(valid) + len(test) == len(monthly) == 69
    return train, valid, test


def to_log(units):
    """Log transform: a fixed formula, nothing is learned from the data."""
    assert (units > 0).all(), 'log needs positive values'
    return np.log(units)


def from_log(log_units):
    """Undo to_log: turn a log forecast back into units."""
    return np.exp(log_units)


def load_train_valid(root):
    """Read the prepared file from notebook 02 and return (train, valid) as monthly Series."""
    df = pd.read_csv(Path(root) / PREPARED_FILE, parse_dates=['month'], index_col='month')
    out = []
    for name in ['train', 'valid']:
        part = df.loc[df['split'] == name, 'units']
        part.index.freq = 'MS'
        out.append(part)
    return tuple(out)


def load_test(root):
    """Rebuild the test months from the raw file. Use ONLY in notebook 05, after freezing the model."""
    return split(make_monthly(load_daily(root)))[2]
