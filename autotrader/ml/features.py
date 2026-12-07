"""Causal features (only data up to and including each day's close)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from ..indicators import rsi
from ..strategy import MarketData

GROUPS = ("momentum", "reversal", "trend", "volatility", "volume", "market", "cross_section")
ANN = np.sqrt(252)


def _bcast(s: pd.Series, like: pd.DataFrame) -> pd.DataFrame:
    s = s.reindex(like.index)
    return pd.DataFrame({c: s for c in like.columns}, index=like.index)


def compute(data: MarketData, trade: list[str], groups: list[str]) -> tuple[np.ndarray, list[str]]:
    """Return X with shape (dates, symbols, features) and the feature names."""
    c = data.close[trade]
    h, lo, v = data.high[trade], data.low[trade], data.volume[trade]
    lc = np.log(c)
    d1 = lc.diff()
    f: dict[str, pd.DataFrame] = {}

    def ret(n):
        return lc - lc.shift(n)

    if "momentum" in groups:
        for n in (5, 21, 63, 126, 252):
            f[f"mom_{n}"] = ret(n)
    if "reversal" in groups:
        f["ret_1"], f["ret_2"] = ret(1), ret(2)
        f["rsi_2"] = rsi(c, 2) / 100 - 0.5
        rng = (h - lo).replace(0, np.nan)
        f["ibs"] = ((c - lo) / rng - 0.5).clip(-0.5, 0.5)
        m, s = c.rolling(20).mean(), c.rolling(20).std()
        f["z_20"] = (c - m) / s.replace(0, np.nan)
    if "trend" in groups:
        s50, s200 = c.rolling(50).mean(), c.rolling(200).mean()
        f["dist_sma50"] = c / s50 - 1
        f["dist_sma200"] = c / s200 - 1
        f["sma50_200"] = s50 / s200 - 1
        f["dd_252"] = c / c.rolling(252).max() - 1
    if "volatility" in groups:
        v21, v63, v252 = (d1.rolling(n).std() * ANN for n in (21, 63, 252))
        f["vol_21"], f["vol_63"] = v21, v63
        f["vol_ratio"] = v21 / v252.replace(0, np.nan) - 1
        f["range_20"] = ((h - lo) / c).rolling(20).mean()
    if "volume" in groups:
        f["vol_z50"] = np.log(v / v.rolling(50).mean()).replace([np.inf, -np.inf], np.nan).fillna(0.0)
    if "market" in groups and "SPY" in data.close:
        spy = data.close["SPY"]
        ls = np.log(spy)
        f["spy_ret_21"] = _bcast(ls - ls.shift(21), c)
        f["spy_dist200"] = _bcast(spy / spy.rolling(200).mean() - 1, c)
        f["spy_vol_21"] = _bcast(ls.diff().rolling(21).std() * ANN, c)
        if "TLT" in data.close:
            lt = np.log(data.close["TLT"])
            f["tlt_ret_21"] = _bcast(lt - lt.shift(21), c)
    if "cross_section" in groups and len(trade) > 1:
        for n in (21, 63, 126):
            f[f"xs_rank_{n}"] = ret(n).rank(axis=1, pct=True) - 0.5
    if not f:  # always have something to learn from
        f["mom_21"] = ret(21)
    names = list(f)
    X = np.stack([f[k].reindex(c.index)[trade].to_numpy(dtype=float) for k in names], axis=-1)
    return X, names


def realized_vol(data: MarketData, trade: list[str], n: int = 21) -> np.ndarray:
    return (np.log(data.close[trade]).diff().rolling(n).std() * ANN).to_numpy(dtype=float)
