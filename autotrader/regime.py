"""Market regime detector: trend (SPY vs 200d SMA) x volatility (20d vol vs 1y median)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from .config import settings

REGIMES = ("bull_calm", "bull_volatile", "bear_calm", "bear_volatile")


def classify(bench_close: pd.Series) -> pd.Series:
    c = settings()["combiner"]
    sma = bench_close.rolling(c["regime_lookback_trend"]).mean()
    vol = bench_close.pct_change().rolling(c["regime_vol_window"]).std() * np.sqrt(252)
    vol_med = vol.rolling(252, min_periods=60).median()
    trend = np.where(bench_close >= sma, "bull", "bear")
    volat = np.where(vol > vol_med, "volatile", "calm")
    reg = pd.Series([f"{t}_{v}" for t, v in zip(trend, volat)], index=bench_close.index)
    return reg[sma.notna() & vol_med.notna()]


def current(bench_close: pd.Series) -> dict:
    reg = classify(bench_close)
    if reg.empty:
        return {"regime": "unknown"}
    c = settings()["combiner"]
    sma = bench_close.rolling(c["regime_lookback_trend"]).mean().iloc[-1]
    vol = bench_close.pct_change().rolling(c["regime_vol_window"]).std().iloc[-1] * np.sqrt(252)
    return {"regime": reg.iloc[-1], "as_of": str(reg.index[-1].date()),
            "price": float(bench_close.iloc[-1]), "sma": float(sma), "vol": float(vol),
            "history": {str(k.date()): v for k, v in reg.iloc[-260:].items()}}


def performance_by_regime(returns: pd.Series, regimes: pd.Series) -> dict:
    out = {}
    df = pd.DataFrame({"r": returns, "g": regimes}).dropna()
    for g in REGIMES:
        r = df.loc[df.g == g, "r"]
        sd = r.std()
        out[g] = {"days": int(len(r)),
                  "sharpe": float(np.sqrt(252) * r.mean() / sd) if len(r) > 20 and sd > 0 else 0.0,
                  "ann_return": float(r.mean() * 252) if len(r) else 0.0}
    return out
