"""Strategy network: how every tested strategy relates to the others, and new pairings it suggests.

Nodes are strategies. Edges come from three places:
  - lineage:   a child bred from a parent by the evolver (or by this module),
  - blend:     a blend built from a partner strategy,
  - similar:   monthly returns that move together (correlation >= `similar_corr`).
Each node also carries its Sharpe in every market regime, so the dashboard can show which part of
the network the regime combiner would lean on today.

Purpose: after every pipeline run, `propose()` looks for pairs of decent strategies whose returns are
close to unrelated (correlation <= `max_corr`) and built from different kinds of rule, estimates how a
50/50 equal-risk blend of the two would have done, and queues the best few as ordinary backlog ideas.
They go through the same backtest, Monte Carlo, black-day and forward tests as everything else and count
as trials in the deflated-Sharpe luck check. Nothing here changes a pass threshold.

Returns come from the equity curves already saved in state/results (sampled roughly every 10 trading
days), turned into month-end returns, so correlations and blend estimates are approximate; the
pipeline's own backtest of the queued blend is the real verdict.
"""
from __future__ import annotations

import json
import re
from datetime import date

import numpy as np
import pandas as pd

from . import backlog, evolve, state
from .config import RESULTS_DIR, settings
from .universes import KIND

FILE = "network.json"
BLEND_RE = re.compile(r"blend with (\S+) \(")


def _cfg() -> dict:
    return {"proposals_per_run": 6, "min_sharpe": 0.6, "max_corr": 0.3, "max_per_strategy": 2,
            "min_overlap_months": 36, "similar_corr": 0.8, "similar_per_node": 2,
            **(settings().get("network") or {})}


def _kind(name: str, e: dict | None) -> str:
    if e is None:
        return "ml" if name.startswith("ml_") else "hand"
    return "blend" if e["family"] == "blend" else KIND.get(e["family"], "other")


def _monthly(res: dict) -> pd.Series | None:
    eq = res.get("equity") or {}
    d, v = eq.get("dates"), eq.get("values")
    if not d or not v or len(d) < 24:
        return None
    s = pd.Series(v, index=pd.to_datetime(d), dtype=float)
    m = s.groupby(s.index.to_period("M")).last()
    r = m.pct_change().dropna()
    return r if len(r) >= 12 and r.std() > 0 else None


def _load(names: list[str]) -> tuple[dict, pd.DataFrame]:
    """regime_perf per strategy and a (months x strategies) return table."""
    regimes, rets = {}, {}
    for n in names:
        p = RESULTS_DIR / f"{n}.json"
        if not p.exists():
            continue
        try:
            res = json.loads(p.read_text())
        except (OSError, json.JSONDecodeError):
            continue
        regimes[n] = {k: round(v.get("sharpe", 0.0), 2) for k, v in (res.get("regime_perf") or {}).items()}
        r = _monthly(res)
        if r is not None:
            rets[n] = r
    return regimes, (pd.DataFrame(rets).sort_index() if rets else pd.DataFrame())


def _parts(e: dict) -> list[dict]:
    if e["family"] == "blend":
        return list(e["params"]["parts"])
    return [{k: e.get(k) for k in ("family", "symbols", "params", "overlays", "trade_symbols")}]


def _families(e: dict) -> frozenset:
    return frozenset(p["family"] for p in _parts(e))


def _blend_entry(a: dict, b: dict) -> dict:
    parts = _parts(a) + _parts(b)
    syms = list(dict.fromkeys(s for x in parts for s in x["symbols"]))
    trade = list(dict.fromkeys(s for x in parts for s in (x.get("trade_symbols") or x["symbols"])))
    return {"family": "blend", "symbols": syms, "trade_symbols": trade, "overlays": [],
            "params": {"parts": parts, "risk_parity": True}}


def candidates(entries: list[dict], R: pd.DataFrame, cfg: dict) -> list[dict]:
    """Best low-correlation pairs among tested backlog ideas, by estimated equal-risk blend Sharpe."""
    by = {e["name"]: e for e in entries}
    pool = [n for n in R.columns if n in by and not by[n].get("timeframe")   # daily rules only (blends are daily)
            and (by[n].get("result") or {}).get("sharpe") is not None
            and by[n]["result"]["sharpe"] >= cfg["min_sharpe"]
            and (by[n]["result"].get("tests") or {}).get("black_day", True) is not False
            and len(_parts(by[n])) <= 3]
    if len(pool) < 2:
        return []
    X = R[pool]
    mu, sd = X.mean().values, X.std().values
    C = X.corr(min_periods=cfg["min_overlap_months"]).values
    # equal-risk weights w_i = (1/sd_i) / (1/sd_i + 1/sd_j); blend mean/var from the pair's moments
    inv = 1 / sd
    wi = inv[:, None] / (inv[:, None] + inv[None, :])
    wj = 1 - wi
    m = wi * mu[:, None] + wj * mu[None, :]
    var = (wi * sd[:, None]) ** 2 + (wj * sd[None, :]) ** 2 + 2 * wi * wj * C * sd[:, None] * sd[None, :]
    with np.errstate(invalid="ignore", divide="ignore"):
        est = np.sqrt(12) * m / np.sqrt(var)
    solo = np.sqrt(12) * mu / sd
    out = []
    iu, ju = np.triu_indices(len(pool), 1)
    ok = np.isfinite(C[iu, ju]) & (C[iu, ju] <= cfg["max_corr"]) & np.isfinite(est[iu, ju])
    for i, j in zip(iu[ok], ju[ok]):
        a, b = by[pool[i]], by[pool[j]]
        if _families(a) & _families(b) or len(_parts(a)) + len(_parts(b)) > 4:
            continue  # same rule on both sides is not a new connection
        gain = est[i, j] - max(solo[i], solo[j])
        if gain <= 0:
            continue
        out.append({"a": pool[i], "b": pool[j], "corr": round(float(C[i, j]), 3),
                    "est_sharpe": round(float(est[i, j]), 2), "gain": round(float(gain), 3)})
    out.sort(key=lambda x: -x["est_sharpe"])
    return out


def propose(entries: list[dict], R: pd.DataFrame, cfg: dict | None = None) -> list[dict]:
    """Queue the best new pairings as backlog ideas (mutates `entries`). Returns the queued pairs."""
    cfg = cfg or _cfg()
    n_max = cfg["proposals_per_run"]
    if n_max <= 0:
        return []
    by = {e["name"]: e for e in entries}
    seen, names, top_id = backlog.taken()   # archived ideas included
    seen |= {evolve.signature(e) for e in entries}
    names |= set(by)
    top_id = max([top_id] + [e.get("id", 0) for e in entries])
    used: dict[str, int] = {}
    next_id = top_id + 1
    today = date.today().isoformat()
    market = None
    queued = []
    for c in candidates(entries, R, cfg):
        if len(queued) >= n_max:
            break
        if used.get(c["a"], 0) >= cfg["max_per_strategy"] or used.get(c["b"], 0) >= cfg["max_per_strategy"]:
            continue
        a, b = by[c["a"]], by[c["b"]]
        child = _blend_entry(a, b)
        sg = evolve.signature(child)
        if sg in seen:
            continue
        if market is None:
            market = evolve._smoke_market(sorted({s for e in entries for s in e["symbols"]} | {"SPY"}))
        if not evolve._runs_ok(child, market):
            continue
        name = f"net{next_id}_{a['name'][:24]}_x_{b['name'][:24]}".replace("-", "_")
        if name in names:
            continue
        child.update({
            "name": name, "id": next_id, "added": today, "status": "queued", "priority": 1,
            "parent": a["name"], "partner": b["name"], "origin": "network",
            "generation": max(a.get("generation", 0), b.get("generation", 0)) + 1,
            "core_idea": "+".join(sorted(_families(a) | _families(b))),
            "summary": (f"Equal-risk blend of {a['name']} and {b['name']} | network link: their monthly returns "
                        f"correlate {c['corr']:+.2f}, estimated blend Sharpe {c['est_sharpe']:.2f}."),
            "why": "two edges that rarely move together smooth each other's bad months",
            "source": "Strategy network (low-correlation pairing); Markowitz (1952) diversification",
            "url": "", "network": {"corr": c["corr"], "est_sharpe": c["est_sharpe"], "gain": c["gain"]},
        })
        entries.append(child)
        seen.add(sg)
        names.add(name)
        used[c["a"]] = used.get(c["a"], 0) + 1
        used[c["b"]] = used.get(c["b"], 0) + 1
        next_id += 1
        queued.append({**c, "name": name})
    return queued


def build(pipe: dict | None = None, queue: bool = False) -> dict:
    """Nodes + edges for the dashboard. With queue=True, also queue new pairings into the backlog."""
    cfg = _cfg()
    pipe = pipe if pipe is not None else state.read("pipeline.json", {"strategies": {}})
    recs = pipe.get("strategies", {})
    entries = backlog.load()
    by = {e["name"]: e for e in entries}
    names = sorted(set(recs) | {e["name"] for e in entries if e.get("result")})
    regimes, R = _load(names)

    queued = []
    if queue and entries and not R.empty:
        queued = propose(entries, R, cfg)
        if queued:
            backlog.save(entries)
            by = {e["name"]: e for e in entries}

    nodes = []
    for n in names + [q["name"] for q in queued]:
        rec, e = recs.get(n, {}), by.get(n)
        bt = rec.get("backtest") or (e or {}).get("result") or {}
        tests = rec.get("tests") or (e or {}).get("result", {}).get("tests") or {}
        stage = rec.get("stage") or ("queued" if e and e.get("status") == "queued" else "candidates")
        passed = bool(tests) and all(tests.get(k) for k in ("backtest", "monte_carlo", "black_day"))
        nodes.append({
            "id": n, "kind": _kind(n, e), "family": (e or {}).get("family", ""), "stage": stage,
            "sharpe": round(bt.get("sharpe", 0) or 0, 2) if bt else None,
            "dd": round(bt.get("max_drawdown", 0) or 0, 3) if bt else None,
            "passed": passed, "luck": bool(rec.get("luck_flag")), "gen": (e or {}).get("generation", 0),
            "origin": (e or {}).get("origin", "evolve" if (e or {}).get("parent") else "seed" if e else None),
            "regime": regimes.get(n, {}),
        })
    ids = {x["id"] for x in nodes}

    edges, have = [], set()

    def add(a, b, t, **kw):
        k = (min(a, b), max(a, b), t)
        if a in ids and b in ids and a != b and k not in have:
            have.add(k)
            edges.append({"s": a, "t": b, "type": t, **kw})

    for e in entries:
        if e["name"] not in ids:
            continue
        if e.get("parent"):
            add(e["parent"], e["name"], "lineage")
        partner = e.get("partner") or (m.group(1) if (m := BLEND_RE.search(e.get("summary", ""))) else None)
        if partner:
            add(partner, e["name"], "blend")
    if not R.empty and R.shape[1] > 1:
        C = R.corr(min_periods=cfg["min_overlap_months"])
        cols = list(C.columns)
        M = C.values.copy()
        np.fill_diagonal(M, np.nan)
        for i, n in enumerate(cols):
            row = np.nan_to_num(M[i], nan=-9)
            for j in np.argsort(-row)[:cfg["similar_per_node"]]:
                if row[j] >= cfg["similar_corr"]:
                    add(n, cols[j], "similar", corr=round(float(row[j]), 2))
    for q in queued:
        add(q["a"], q["name"], "proposed", corr=q["corr"])
        add(q["b"], q["name"], "proposed", corr=q["corr"])

    # recent proposals (this run and earlier ones) with their verdicts, newest first
    recent = []
    for e in sorted((x for x in entries if x.get("origin") == "network"), key=lambda x: -x.get("id", 0))[:40]:
        res = e.get("result") or {}
        recent.append({"name": e["name"], "a": e.get("parent"), "b": e.get("partner"), **(e.get("network") or {}),
                       "status": e.get("status"), "sharpe": res.get("sharpe"), "added": e.get("added")})
    acct = state.read("account.json")
    out = {"generated": state.now(), "nodes": nodes, "edges": edges, "proposals": recent,
           "queued_now": [q["name"] for q in queued],
           "regime_now": (acct.get("regime") or {}).get("regime"),
           "settings": {k: cfg[k] for k in ("max_corr", "min_sharpe", "similar_corr", "proposals_per_run")},
           "note": "Correlations use month-end returns from saved equity curves (approximate)."}
    return out


def run(pipe: dict | None = None) -> dict:
    """Pipeline hook: queue new pairings, then write state/network.json for the dashboard."""
    out = build(pipe, queue=True)
    state.write(FILE, out)
    return out
