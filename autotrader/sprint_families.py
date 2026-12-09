"""Rule families invented by the 2-hour research sprints (autotrader/sprint.py, Jaylen 2026-12-09).

Every sprint invents one brand-new category of strategy. Its rule goes here as a normal `@family` (so the
pipeline, laptop tester, autogen and blends can all use it), together with:
- a `NEW_CATEGORIES` entry: the category's name, its families, the reason it might work and the source, and
- a sampler in `SAMPLERS`: `fn(rng) -> idea dict` (family, symbols, trade_symbols, params, overlays) that draws
  one random setting from the category's grid. sprint.py uses it to queue the category's share of the next hour.

Same rules as every family: only data up to close t decides the weight held over t+1, |weights| sum <= 1.
"""
from __future__ import annotations

import random

import numpy as np
import pandas as pd

from .families import _rebalance, _sma, family

NEW_CATEGORIES: dict[str, dict] = {}
SAMPLERS: dict[str, callable] = {}

SECTORS = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
RISK_ON = ["SPY", "QQQ", "IWM", "DIA", "XLK", "SMH", "SSO", "QLD", "UPRO", "TQQQ"]
RISK_OFF = ["IEF", "TLT", "SHY", "GLD", "cash"]


def _idea(fam: str, members: list[str], on: str, off: str, params: dict, overlays: list) -> dict:
    trade = [on] + ([off] if off != "cash" else [])
    syms = list(dict.fromkeys(members + trade + (["SPY"] if overlays else [])))
    return {"family": fam, "symbols": syms, "trade_symbols": trade, "params": params, "overlays": overlays}


# ---------------------------------------------------------------- sprint 1 (2026-12-09): correlation regime

def implied_avg_corr(rets: pd.DataFrame, n: int) -> pd.Series:
    """Average pairwise correlation of the columns over the last n days, from the equal-weight basket's
    variance (the formula behind CBOE's implied-correlation index, applied to realized returns):
    rho = (N^2 var_p - sum var_i) / ((sum sd_i)^2 - sum var_i)."""
    k = rets.shape[1]
    var_p = rets.mean(axis=1).rolling(n).var()
    sd = rets.rolling(n).std()
    s_var = (sd ** 2).sum(axis=1, min_count=k)
    s_sd = sd.sum(axis=1, min_count=k)
    rho = (k * k * var_p - s_var) / (s_sd ** 2 - s_var)
    return rho.clip(-1, 1)


@family
def correlation_regime(d, members=tuple(SECTORS), risk_on="SPY", risk_off="IEF", n=21, lookback=252, q=0.8,
                       trend=0, freq="D"):
    """Hold `risk_on` unless the sector ETFs move in lockstep. When the n-day average pairwise correlation
    of the members is above its own q-quantile over the last `lookback` days (diversification breaking down,
    which Pollet & Wilson 2010 show precedes weak/volatile markets), switch to `risk_off` ("cash" = flat).
    trend > 0: only go risk-off when risk_on is also below its trend-day average."""
    mem = [m for m in members if m in d.close.columns]
    rho = implied_avg_corr(d.close[mem].pct_change(), n)
    hi = rho > rho.rolling(lookback, min_periods=max(n, lookback // 2)).quantile(q)
    if trend:
        hi &= d.close[risk_on] < _sma(d.close[risk_on], trend)
    ok = rho.notna()
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = np.where(ok & ~hi, 1.0, 0.0)
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok & hi, 1.0, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_correlation_regime(rng: random.Random) -> dict:
    on, off = rng.choice(RISK_ON), rng.choice(RISK_OFF)
    params = {"members": SECTORS, "risk_on": on, "risk_off": off, "n": rng.choice([10, 15, 21, 30, 42, 63]),
              "lookback": rng.choice([126, 252, 504, 756]), "q": rng.choice([0.6, 0.7, 0.75, 0.8, 0.85, 0.9]),
              "trend": rng.choice([0, 0, 100, 150, 200]), "freq": rng.choice(["D", "W"])}
    overlays = ["vol_target"] if rng.random() < 0.25 else []
    return _idea("correlation_regime", SECTORS, on, off, params, overlays)


NEW_CATEGORIES["correlation_regime"] = {
    "families": ["correlation_regime"], "sprint": 1, "added": "2026-12-09",
    "summary": "Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high "
               "versus its own history), back in when they decouple.",
    "why": "high average correlation means diversification is breaking down and predicts weak, volatile markets",
    "source": "Pollet & Wilson, 'Average correlation and stock market returns' (J. Financial Economics 2010)",
    "url": "https://doi.org/10.1016/j.jfineco.2009.12.004"}
SAMPLERS["correlation_regime"] = _sample_correlation_regime
