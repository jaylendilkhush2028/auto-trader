from __future__ import annotations

import numpy as np
import pandas as pd

TRADING_DAYS = 252


def equity_curve(returns: pd.Series, start: float = 1.0) -> pd.Series:
    return start * (1 + returns.fillna(0)).cumprod()


def max_drawdown(returns: pd.Series) -> float:
    eq = equity_curve(returns)
    return float((eq / eq.cummax() - 1).min()) if len(eq) else 0.0


def sharpe(returns: pd.Series) -> float:
    r = returns.dropna()
    sd = r.std()
    return float(np.sqrt(TRADING_DAYS) * r.mean() / sd) if sd and sd > 0 else 0.0


def sortino(returns: pd.Series) -> float:
    r = returns.dropna()
    down = r[r < 0].std()
    return float(np.sqrt(TRADING_DAYS) * r.mean() / down) if down and down > 0 else 0.0


def cagr(returns: pd.Series) -> float:
    r = returns.dropna()
    if len(r) < 2:
        return 0.0
    total = float((1 + r).prod())
    years = len(r) / TRADING_DAYS
    return total ** (1 / years) - 1 if total > 0 else -1.0


def summarize(returns: pd.Series, trades: pd.DataFrame | None = None) -> dict:
    r = returns.dropna()
    out = {
        "total_return": float((1 + r).prod() - 1) if len(r) else 0.0,
        "cagr": cagr(r),
        "sharpe": sharpe(r),
        "sortino": sortino(r),
        "max_drawdown": max_drawdown(r),
        "volatility": float(r.std() * np.sqrt(TRADING_DAYS)) if len(r) else 0.0,
        "best_day": float(r.max()) if len(r) else 0.0,
        "worst_day": float(r.min()) if len(r) else 0.0,
        "days": int(len(r)),
        "skew": float(r.skew()) if len(r) > 2 else 0.0,
        "kurtosis": float(r.kurt() + 3) if len(r) > 3 else 3.0,   # raw kurtosis (normal = 3)
        "years": round(len(r) / TRADING_DAYS, 2),
    }
    if trades is not None:
        n = len(trades)
        out["trades"] = int(n)
        if n:
            wins = trades["return"] > 0
            out["win_rate"] = float(wins.mean())
            out["avg_trade"] = float(trades["return"].mean())
            gp = trades.loc[wins, "return"].sum()
            gl = -trades.loc[~wins, "return"].sum()
            out["profit_factor"] = float(gp / gl) if gl > 0 else float("inf") if gp > 0 else 0.0
            out["avg_hold_days"] = float(trades["days"].mean())
        else:
            out.update(win_rate=0.0, avg_trade=0.0, profit_factor=0.0, avg_hold_days=0.0)
    return out
