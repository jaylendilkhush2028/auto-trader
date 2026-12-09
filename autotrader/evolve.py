"""Breed new backlog ideas from near-misses (strategies that failed, but not by much).

After every pipeline run, the best rejected backlog ideas become parents. Each parent gets a few
children aimed at its failing test:
  - risk overlays (vol targeting, crash-vol halving, market trend filter) for drawdown / black-day /
    Monte Carlo failures,
  - blends with an unrelated near-miss (different kind of rule), the standard way to lift Sharpe,
  - a move to sibling markets, weekly rebalancing when it traded too rarely, and small parameter steps.
Children are queued at the front of the backlog and tested like any other idea. Every child counts
as a trial in the deflated-Sharpe luck check, which is where mutation-driven overfitting shows up.
"""
from __future__ import annotations

import hashlib
import inspect
import json
from datetime import date

from . import backlog
from .config import settings
from .families import FAMILIES
from .universes import KIND, SIBLINGS, U

OVERLAY_TXT = {"vol_target": "sized to 10% target volatility", "crash_vol": "half size in high-volatility markets",
               "market_trend": "only while SPY is above its 200-day"}
SYMBOL_PARAMS = {"risky", "safe", "canary", "risk_on", "risk_off", "members", "a", "b", "num", "den", "leader",
                 "equity", "bond", "eq", "on", "market", "gate", "target", "parts"}


def signature(e: dict) -> str:
    parts = [e["family"], sorted(e["symbols"]), e.get("params") or {}, e.get("overlays") or [],
             sorted(e.get("trade_symbols") or [])]
    if e.get("timeframe"):  # intraday ideas: the bar size and overnight rule are part of the idea
        parts += [e["timeframe"], bool(e.get("flat_overnight", True))]
    key = json.dumps(parts, sort_keys=True, default=str)
    return hashlib.sha1(key.encode()).hexdigest()[:12]


def _cfg():
    return {"parents_per_run": 8, "children_per_parent": 8, "min_parent_sharpe": 0.6, "max_generation": 3,
            **settings().get("evolution", {})}


def _kind(e: dict) -> str:
    if e["family"] == "blend":
        return "blend"
    return KIND.get(e["family"], "other")


def _uni_name(symbols: list) -> str | None:
    for k, v in U.items():
        if list(v) == list(symbols):
            return k
    return None


def _child(parent: dict, change: str, **upd) -> dict:
    c = {k: v for k, v in parent.items() if k not in ("id", "status", "result", "evolved", "queued_at", "added")}
    c.update(upd)
    c["parent"] = parent["name"]
    c["generation"] = parent.get("generation", 0) + 1
    c["core_idea"] = parent.get("core_idea", parent["family"])
    c["summary"] = f"{parent['summary'].rstrip('.')} | mutation: {change}."
    c["source"] = parent.get("source", "")
    c["priority"] = 1
    return c


def children_of(p: dict, partners: list[dict]) -> list[dict]:
    res = p.get("result") or {}
    tests = res.get("tests") or {}
    out = []
    have = {(o if isinstance(o, str) else o[0]) for o in p.get("overlays") or []}
    # 1) risk overlays: fix drawdown, Monte Carlo and black-day failures
    for ov in ("vol_target", "crash_vol", "market_trend"):
        if ov in have:
            continue
        syms = list(p["symbols"])
        trade = p.get("trade_symbols") or None
        if ov in ("crash_vol", "market_trend") and "SPY" not in syms:
            trade, syms = trade or list(syms), syms + ["SPY"]
        out.append(_child(p, f"add overlay ({OVERLAY_TXT[ov]})", overlays=list(p.get("overlays") or []) + [ov],
                          symbols=syms, **({"trade_symbols": trade} if trade else {})))
    if "vol_target" in have:
        ovs = [o for o in p["overlays"] if (o if isinstance(o, str) else o[0]) != "vol_target"]
        out.append(_child(p, "tighter 7% vol target", overlays=ovs + [["vol_target", {"target": 0.07}]]))
    # 2) blend with unrelated near-misses (different kind of rule): diversification lifts Sharpe
    for q in partners:
        if q["name"] == p["name"] or _kind(q) == _kind(p) or len(out) >= 6:
            continue
        parts = []
        for x in (p, q):
            if x["family"] == "blend":
                parts += x["params"]["parts"]
            else:
                parts.append({k: x.get(k) for k in ("family", "symbols", "params", "overlays", "trade_symbols")})
        if len(parts) > 4:
            continue
        syms = list(dict.fromkeys(s for x in parts for s in x["symbols"]))
        trade = list(dict.fromkeys(s for x in parts for s in (x.get("trade_symbols") or x["symbols"])))
        for rp in (False, True):
            out.append(_child(p, f"blend with {q['name']} ({'equal risk' if rp else 'equal weight'})",
                              family="blend", symbols=syms, trade_symbols=trade, overlays=[],
                              params={"parts": parts, "risk_parity": rp}))
        break
    if p["family"] == "blend":
        return out
    params = p.get("params") or {}
    sig = inspect.signature(FAMILIES[p["family"]]).parameters
    # 3) same rule on sibling markets (only rules that don't name specific tickers)
    uni = _uni_name(p["symbols"])
    if uni and not (set(params) & SYMBOL_PARAMS) and not p.get("trade_symbols"):
        for group in SIBLINGS:
            if uni in group:
                for sib in group:
                    if sib != uni:
                        out.append(_child(p, f"same rule on {sib}", symbols=list(U[sib])))
    # 4) weekly instead of monthly rebalancing when it traded too rarely
    if (res.get("trades") or 0) < 100 and "freq" in sig and params.get("freq", sig["freq"].default) == "M":
        out.append(_child(p, "rebalance weekly", params={**params, "freq": "W"}))
    # 5) small parameter steps on numeric settings
    for name, prm in sig.items():
        if name in SYMBOL_PARAMS or name == "d":
            continue
        cur = params.get(name, prm.default)
        if isinstance(cur, bool) or not isinstance(cur, (int, float)) or cur == 0:
            continue
        for mult in (0.5, 1.5):
            new = type(cur)(round(cur * mult)) if isinstance(cur, int) else round(cur * mult, 4)
            if new != cur and new > 0:
                out.append(_child(p, f"{name} {cur} -> {new}", params={**params, name: new}))
        if sum(1 for c in out if "->" in c["summary"]) >= 4:
            break
    if not tests.get("black_day", True) and "vol_target" not in have:
        out.sort(key=lambda c: "overlay" not in c["summary"])  # put risk fixes first
    return out


def _smoke_market(symbols: list[str]):
    """Small random market used only to check that a child runs without errors."""
    import numpy as np
    import pandas as pd

    from .strategy import MarketData
    rng = np.random.default_rng(0)
    idx = pd.bdate_range("2014-01-01", "2017-12-31")
    frames = {}
    for s in symbols:
        c = 100 * np.exp(np.cumsum(rng.normal(0.0003, 0.01, len(idx))))
        hi, lo = c * 1.005, c * 0.995
        frames[s] = pd.DataFrame({"open": c, "high": hi, "low": lo, "close": c, "volume": 1e6}, index=idx)
    return MarketData.from_bars(frames)


def _runs_ok(c: dict, market) -> bool:
    try:
        s = backlog.make_strategy({**c, "name": "check"})
        w = s.target(market.subset(s.symbols))
        return bool((w.abs().sum(axis=1) <= 1 + 1e-9).all())
    except Exception as exc:  # a broken child must never reach candidates/ (it would stop CI)
        print(f"[evolve] dropped child of {c.get('parent')}: {exc}")
        return False


def run(pipe: dict | None = None) -> list[str]:
    """Add children of the best near-misses to the backlog. Returns the new names."""
    cfg = _cfg()
    entries = backlog.load()
    if not entries:
        return []
    seen = {signature(e) for e in entries}
    names = {e["name"] for e in entries}
    tested = [e for e in entries if e.get("status") == "rejected" and (e.get("result") or {}).get("sharpe") is not None
              and not backlog.is_intraday_entry(e)]  # intraday ideas get their variations from autogen
    # parents: good Sharpe first, but under the beat-the-market rule (2026-12-08) ideas whose yearly return
    # is within 5 points of SPY's come before high-Sharpe ideas that earn far less than the market
    def _near_market(e):
        x = e["result"].get("excess_cagr")
        return x is not None and x >= -0.05
    near = sorted((e for e in tested if e["result"]["sharpe"] >= cfg["min_parent_sharpe"]),
                  key=lambda e: (_near_market(e), e["result"]["sharpe"]), reverse=True)
    parents = [e for e in near if not e.get("evolved") and e.get("generation", 0) < cfg["max_generation"]]
    parents = parents[:cfg["parents_per_run"]]
    next_id = max(e["id"] for e in entries) + 1
    today = date.today().isoformat()
    added = []
    market = _smoke_market(sorted({s for e in entries for s in e["symbols"]} | {"SPY"})) if parents else None
    for p in parents:
        p["evolved"] = today
        n = 0
        for c in children_of(p, near[:12]):
            if n >= cfg["children_per_parent"]:
                break
            sg = signature(c)
            if sg in seen or not _runs_ok(c, market):
                continue
            seen.add(sg)
            c["name"] = f"evo{next_id}_{p['name'][:40]}".replace("-", "_")
            if c["name"] in names:
                continue
            c.update(id=next_id, added=today, status="queued")
            entries.append(c)
            names.add(c["name"])
            added.append(c["name"])
            next_id += 1
            n += 1
    backlog.save(entries)
    return added
