"""Functions used by more than one notebook.

Written with Claude (Anthropic), asked for the rise/fall split and its lags.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "figures"
SEED = 2026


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
