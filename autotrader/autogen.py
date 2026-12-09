"""Keep the research queue from ever running dry (Jaylen, 2026-12-09: "it should keep testing ... just keep
finding more strats").

After each pipeline run, if fewer than `research_queue.refill_below` ideas are queued, new ideas are generated
from tested ones: a template idea is picked (ideas closest to beating SPY are picked most often) and given
1-3 random mutations: other settings for its numbers, a different equity ETF (including the leveraged ones
`max_etf_leverage` allows) or safe-haven ETF, or a risk overlay switched on or off. Every new idea is checked
to run without errors and without leverage above 1 on a small random market, de-duplicated by signature,
and counts as a trial in the deflated-Sharpe luck check like everything else.
"""
from __future__ import annotations

import inspect
import random
from datetime import date

from . import backlog
from .config import settings
from .evolve import _runs_ok, _smoke_market, signature
from .families import FAMILIES
from .universes import LEVERAGE

EQUITY = ["SPY", "QQQ", "XLK", "SMH", "IWM", "DIA", "XLY", "SSO", "QLD", "UPRO", "TQQQ"]
SAFE = ["IEF", "TLT", "SHY", "GLD"]
SKIP_NUM = {"d"}
OVERLAYS = ("vol_target", "crash_vol", "market_trend")


def _cfg() -> dict:
    rq = settings().get("research_queue", {})
    return {"refill_below": rq.get("refill_below", 2000), "refill_to": rq.get("refill_to", 3000),
            "max_lev": rq.get("max_etf_leverage", 1)}


def _swap(e: dict, old: str, new: str) -> None:
    # the old ticker may still be a signal (e.g. SPY in a SPY/TLT ratio), so it stays in the data list
    e["symbols"] = list(dict.fromkeys(list(e["symbols"]) + [new]))
    if e.get("trade_symbols"):
        e["trade_symbols"] = list(dict.fromkeys(new if s == old else s for s in e["trade_symbols"]))


def _mutate(t: dict, rng: random.Random, equity: list[str]) -> tuple[dict, list[str]] | None:
    e = {k: v for k, v in t.items() if k in ("family", "symbols", "trade_symbols", "params", "overlays",
                                              "core_idea", "source", "url", "why", "summary")}
    e["symbols"], e["params"] = list(e["symbols"]), dict(e.get("params") or {})
    e["overlays"] = list(e.get("overlays") or [])
    if e.get("trade_symbols"):
        e["trade_symbols"] = list(e["trade_symbols"])
    if e["family"] == "blend":
        return None
    sig = inspect.signature(FAMILIES[e["family"]]).parameters
    changes = []
    for _ in range(rng.randint(1, 3)):
        kind = rng.choice(["num", "num", "equity", "safe", "overlay"])
        p = e["params"]
        if kind == "num":
            nums = [n for n, prm in sig.items() if n not in SKIP_NUM
                    and isinstance(p.get(n, prm.default), (int, float)) and not isinstance(p.get(n, prm.default), bool)
                    and p.get(n, prm.default) != 0]
            if not nums:
                continue
            n = rng.choice(nums)
            cur = p.get(n, sig[n].default)
            new = cur * rng.choice([0.5, 0.7, 0.8, 1.25, 1.5, 2.0])
            if isinstance(cur, int):
                new = max(1, int(round(new)))
            elif 0 < cur < 1:
                new = round(min(0.99, max(0.01, new)), 3)
            elif -100 <= cur < 0:
                new = round(max(-99.0, min(-1.0, new)), 2)
            else:
                new = round(new, 3)
            if new == cur:
                continue
            p[n] = new
            changes.append(f"{n} {cur} -> {new}")
        elif kind == "equity":
            for key in ("risk_on", "equities", "a", "eq", "target", "equity"):
                if key in p and p[key]:
                    v = p[key]
                    old = v[0] if isinstance(v, list) else v
                    if old not in EQUITY:
                        break
                    new = rng.choice([x for x in equity if x != old])
                    p[key] = [new] + list(v[1:]) if isinstance(v, list) else new
                    _swap(e, old, new)
                    changes.append(f"{old} -> {new}")
                    break
            else:
                symbol_params = {"risky", "safe", "members", "num", "den", "leader", "b", "bond", "on", "risk_off"}
                if len(e["symbols"]) == 1 and not (set(p) & symbol_params) and e["symbols"][0] in EQUITY:
                    old = e["symbols"][0]
                    new = rng.choice([x for x in equity if x != old])
                    e["symbols"] = [new]
                    changes.append(f"{old} -> {new}")
        elif kind == "safe":
            for key in ("risk_off", "bond", "safe"):
                if key in p and p[key]:
                    v = p[key]
                    old = v[0] if isinstance(v, (list, tuple)) else v
                    if old not in SAFE:
                        break
                    new = rng.choice([x for x in SAFE if x != old])
                    p[key] = [new] + list(v[1:]) if isinstance(v, (list, tuple)) else new
                    _swap(e, old, new)
                    changes.append(f"{old} -> {new}")
                    break
        else:
            names = [o if isinstance(o, str) else o[0] for o in e["overlays"]]
            ov = rng.choice(OVERLAYS)
            if ov in names:
                e["overlays"] = [o for o in e["overlays"] if (o if isinstance(o, str) else o[0]) != ov]
                changes.append(f"drop overlay {ov}")
            else:
                e["overlays"].append(ov)
                if ov in ("crash_vol", "market_trend") and "SPY" not in e["symbols"]:
                    e["trade_symbols"] = e.get("trade_symbols") or list(e["symbols"])
                    e["symbols"] = e["symbols"] + ["SPY"]
                changes.append(f"add overlay {ov}")
    return (e, changes) if changes else None


def refill(seed: int | None = None) -> list[str]:
    """Top the backlog back up to refill_to queued ideas when it has fallen below refill_below."""
    cfg = _cfg()
    entries = backlog.load()
    queued = sum(1 for e in entries if e.get("status") == "queued" and e.get("leverage", 1) <= cfg["max_lev"])
    if not entries or queued >= cfg["refill_below"]:
        return []
    want = cfg["refill_to"] - queued
    rng = random.Random(seed if seed is not None else date.today().toordinal() * 7919 + len(entries))
    equity = [x for x in EQUITY if LEVERAGE.get(x, 1) <= cfg["max_lev"]]
    templates = [e for e in entries if e["family"] != "blend"]
    tested = [e for e in templates if (e.get("result") or {}).get("sharpe") is not None]

    def weight(e):  # ideas closest to beating the market are picked most often
        r = e.get("result") or {}
        x = r.get("excess_cagr")
        return max(0.05, 1.0 + 10 * x) if x is not None else max(0.05, 0.3 + (r.get("sharpe") or 0) * 0.3)
    pool = tested or templates
    weights = [weight(e) for e in pool]
    seen = {signature(e) for e in entries}
    names = {e["name"] for e in entries}
    next_id = max(e.get("id", 0) for e in entries) + 1
    market = _smoke_market(sorted({s for e in pool for s in e["symbols"]} | set(EQUITY) | set(SAFE)))
    today = date.today().isoformat()
    added, tries = [], 0
    while len(added) < want and tries < want * 6:
        tries += 1
        t = rng.choices(pool, weights=weights)[0]
        m = _mutate(t, rng, equity)
        if not m:
            continue
        e, changes = m
        traded = e.get("trade_symbols") or e["symbols"]
        lev = max([LEVERAGE.get(s, 1) for s in traded] + [1])
        if lev > cfg["max_lev"]:
            continue
        sg = signature(e)
        if sg in seen or not _runs_ok({**e, "parent": t["name"]}, market):
            continue
        seen.add(sg)
        name = f"auto{next_id}_{e['family']}"
        if name in names:
            continue
        e.update(id=next_id, name=name, added=today, status="queued", priority=4, origin="autogen", parent=t["name"],
                 generation=t.get("generation", 0) + 1,
                 summary=f"{t['summary'].split(' | ')[0].rstrip('.')} | variation: {'; '.join(changes)}.")
        e.setdefault("core_idea", t["family"])
        e.setdefault("source", t.get("source", ""))
        e.setdefault("why", t.get("why", ""))
        if lev > 1:
            e["leverage"] = lev
        entries.append(e)
        names.add(name)
        added.append(name)
        next_id += 1
    backlog.save(entries)
    return added
