"""Vectorised daily backtester with commissions + slippage and trade extraction."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from .config import settings
from .metrics import summarize
from .strategy import MarketData, Strategy


@dataclass
class BacktestResult:
    returns: pd.Series          # daily net portfolio returns
    weights: pd.DataFrame       # held weights (after the one-day lag)
    trades: pd.DataFrame        # one row per round trip per symbol
    turnover: pd.Series
    stats: dict


def run(strategy: Strategy, data: MarketData, cost_bps: float | None = None) -> BacktestResult:
    cfg = settings()["backtest"]
    if cost_bps is None:
        cost_bps = cfg["commission_bps"] + cfg["slippage_bps"]
    if strategy.symbols:
        data = data.subset(strategy.symbols)
    target = strategy.target(data)
    close = data.close[target.columns]
    rets = close.pct_change().fillna(0.0)
    held = target.shift(1).fillna(0.0)            # decide at close t, hold over t+1
    gross = (held * rets).sum(axis=1)
    turnover = held.diff().abs().sum(axis=1).fillna(held.abs().sum(axis=1))
    net = gross - turnover * cost_bps / 1e4
    # drop the warm-up period before the strategy ever takes a position
    active = held.abs().sum(axis=1) > 0
    if active.any():
        first = active.idxmax()
        net, held, turnover = net.loc[first:], held.loc[first:], turnover.loc[first:]
    trades = extract_trades(held, rets.loc[held.index], cost_bps)
    return BacktestResult(net, held, trades, turnover, summarize(net, trades))


def extract_trades(held: pd.DataFrame, rets: pd.DataFrame, cost_bps: float) -> pd.DataFrame:
    """A trade = a continuous run of non-zero, same-sign exposure in one symbol."""
    rows = []
    for sym in held.columns:
        w = held[sym].values
        r = rets[sym].values
        sign = np.sign(w)
        i, n = 0, len(w)
        while i < n:
            if sign[i] == 0:
                i += 1
                continue
            j = i
            while j + 1 < n and sign[j + 1] == sign[i]:
                j += 1
            seg = sign[i] * r[i:j + 1]
            ret = float(np.prod(1 + seg) - 1 - 2 * cost_bps / 1e4)
            rows.append({"symbol": sym, "entry": held.index[i], "exit": held.index[j],
                         "side": "long" if sign[i] > 0 else "short",
                         "days": int(j - i + 1), "return": ret})
            i = j + 1
    return pd.DataFrame(rows, columns=["symbol", "entry", "exit", "side", "days", "return"])


def evaluate(result: BacktestResult) -> tuple[bool, list[str]]:
    p = settings()["backtest"]["pass"]
    s = result.stats
    reasons = []
    if s["years"] < settings()["backtest"]["min_years"]:
        reasons.append(f"only {s['years']} years of history (< {settings()['backtest']['min_years']})")
    if s["total_return"] <= p["min_total_return"]:
        reasons.append(f"total return {s['total_return']:.1%} not positive after costs")
    if s["sharpe"] < p["min_sharpe"]:
        reasons.append(f"Sharpe {s['sharpe']:.2f} < {p['min_sharpe']}")
    if -s["max_drawdown"] > p["max_drawdown"]:
        reasons.append(f"max drawdown {-s['max_drawdown']:.1%} > {p['max_drawdown']:.0%}")
    if s["trades"] < p["min_trades"]:
        reasons.append(f"{s['trades']} trades < {p['min_trades']}")
    return (not reasons), reasons
