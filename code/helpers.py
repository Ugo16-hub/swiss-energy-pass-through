"""Functions used by more than one notebook.

Written with Claude (Anthropic), asked for the rise/fall split, its lags and the test periods.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "figures"
SEED = 2026

# Crisis windows of the walk-forward test. All remaining test months are "other months".
CRISES = {"2022 shock": ("2022-03", "2023-02"), "2026 shock": ("2026-03", "2026-11")}


def period_of(months):
    """Label each month as '2022 shock', '2026 shock' or 'Other months'."""
    label = pd.Series("Other months", index=months)
    for name, (start, end) in CRISES.items():
        label.loc[start:end] = name
    return label


def rise_fall_lags(price, n_lags):
    """Monthly change of a world price, split into rises and falls, with lags 0..n_lags.

    rise = max(change, 0) and fall = min(change, 0), so rise + fall = change.
    """
    change = price.diff()
    columns = {}
    for lag in range(n_lags + 1):
        columns[f"rise_{lag}"] = change.clip(lower=0).shift(lag)
        columns[f"fall_{lag}"] = change.clip(upper=0).shift(lag)
    return pd.DataFrame(columns)
