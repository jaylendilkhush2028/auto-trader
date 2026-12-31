"""Virtual accounts: every forward-testing / approved strategy runs in its own virtual paper account
(default $100k, Jaylen 2026-12-07), priced from real market data (Yahoo Finance, or Alpaca data once keys
exist). Fills are whole shares at the run's live price, minus commission + slippage on traded value."""
from __future__ import annotations

import numpy as np
import pandas as pd

from . import state
from .config import settings

FILE = "ledger.json"
INTRADAY_FILE = "intraday_ledger.json"   # intraday strategies' accounts, written only by the intraday runner


def load(file: str = FILE) -> dict:
    return state.read(file, {"sleeves": {}})


def save(led: dict, file: str = FILE) -> None:
    state.write(file, led)


def open_sleeve(led: dict, name: str, capital: float, purpose: str) -> None:
    led["sleeves"][name] = {"purpose": purpose, "start_capital": capital, "cash": capital,
                            "positions": {}, "opened": state.now()[:10], "history": []}


def before_restart(day: str | None) -> bool:
    """True if `day` is before `forward_test.restart_on` (the bot was off for weeks, so older tests start over)."""
    cut = settings()["forward_test"].get("restart_on")
    return bool(cut and day and str(day) < str(cut))


def value(sleeve: dict, prices: dict[str, float]) -> float:
    return sleeve["cash"] + sum(q * prices.get(s, 0.0) for s, q in sleeve["positions"].items())


def rebalance(sleeve: dict, weights: dict[str, float], prices: dict[str, float], day: str,
              whole_shares: bool = True, cost_bps: float | None = None) -> float:
    """Move the account to target weights at `prices` (whole shares), charging costs. Returns equity.
    `cost_bps` (one-way) overrides the daily backtest cost, e.g. for intraday fills."""
    cfg = settings()["backtest"]
    cost = (cfg["commission_bps"] + cfg["slippage_bps"] if cost_bps is None else cost_bps) / 1e4
    eq = value(sleeve, prices)
    new_pos = {}
    traded = 0.0
    for sym in set(weights) | set(sleeve["positions"]):
        px = prices.get(sym)
        if not px:
            if sym in sleeve["positions"]:
                new_pos[sym] = sleeve["positions"][sym]
            continue
        tgt_q = weights.get(sym, 0.0) * eq * (1 - cost) / px  # leave room for costs
        if whole_shares:
            tgt_q = float(int(tgt_q))  # toward zero, like a real order for whole shares
        cur_q = sleeve["positions"].get(sym, 0.0)
        traded += abs(tgt_q - cur_q) * px
        if abs(tgt_q) > 1e-9:
            new_pos[sym] = tgt_q
    fees = traded * cost
    invested = sum(q * prices.get(s, 0.0) for s, q in new_pos.items())
    sleeve["positions"] = {s: round(q, 6) for s, q in new_pos.items()}
    sleeve["cash"] = eq - invested - fees
    eq_after = value(sleeve, prices)
    hist = sleeve["history"]
    if hist and hist[-1]["date"] == day:
        hist[-1] = {"date": day, "equity": eq_after}
    else:
        hist.append({"date": day, "equity": eq_after})
    return eq_after


def stats(sleeve: dict) -> dict:
    h = sleeve.get("history", [])
    if not h:
        return {"days": 0, "return": 0.0, "drawdown": 0.0, "max_drawdown": 0.0, "sharpe": 0.0,
                "worst_day": 0.0, "rolling_sharpe": 0.0}
    eq = pd.Series([x["equity"] for x in h], index=[x["date"] for x in h])
    eq = pd.concat([pd.Series([sleeve["start_capital"]], index=["start"]), eq])
    r = eq.pct_change().dropna()
    dd = eq / eq.cummax() - 1
    win = settings()["combiner"]["rolling_window"]
    rr = r.iloc[-win:]
    sh = lambda x: float(np.sqrt(252) * x.mean() / x.std()) if len(x) > 2 and x.std() > 0 else 0.0
    return {"days": int(len(r)), "return": float(eq.iloc[-1] / eq.iloc[0] - 1),
            "drawdown": float(dd.iloc[-1]), "max_drawdown": float(dd.min()), "sharpe": sh(r),
            "worst_day": float(r.min()) if len(r) else 0.0, "win_days": float((r > 0).mean()) if len(r) else 0.0,
            "rolling_sharpe": sh(rr), "equity": float(eq.iloc[-1])}
