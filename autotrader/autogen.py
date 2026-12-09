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


def _intraday_ok(e: dict) -> bool:
    """An intraday variation must run, stay within 1x, be flat at the close (if it says so) and not look ahead
    (same weights with the last bars cut off) on random bars. 2026-12-09: a stretched momentum_last hold window
    looked ahead; this check now catches that kind of variation before it is queued."""
    try:
        from . import intraday
        from .strategy import MarketData
        s = backlog.make_strategy({**e, "name": "check"})
        data = MarketData.from_bars(_smoke_intraday(tuple(s.symbols), s.timeframe))
        w = intraday.intraday_target(s, data)
        if (w.abs().sum(axis=1) > 1 + 1e-9).any():
            return False
        import numpy as np
        cut = w.index[-max(10, len(w) // 7)]
        trunc = MarketData(*(getattr(data, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
        part = intraday.intraday_target(s, trunc)
        if not np.allclose(w.loc[:cut].iloc[:-1].values, part.iloc[:-1].values, equal_nan=True):
            print(f"[autogen] dropped intraday variation of {e.get('rule')}: looks ahead")
            return False
        return not (s.flat_overnight and (w[intraday.last_bar_mask(w.index)].abs().sum(axis=1) > 0).any())
    except Exception as exc:  # a broken idea must never reach candidates/
        print(f"[autogen] dropped intraday variation of {e.get('rule')}: {exc}")
        return False


_SMOKE: dict = {}


def _smoke_intraday(symbols: tuple, tf: str) -> dict:
    """60 sessions of random regular-hours bars (New York time) for the run check."""
    import numpy as np
    import pandas as pd
    from . import intraday
    key = (symbols, tf)
    if key not in _SMOKE:
        rng = np.random.default_rng(0)
        step = intraday.MINUTES[tf]
        days = pd.bdate_range("2024-01-02", periods=60)
        idx = pd.DatetimeIndex([d + pd.Timedelta(minutes=m) for d in days for m in range(570, 960, step)])
        out = {}
        for s in symbols:
            c = 100 * np.exp(np.cumsum(rng.normal(0, 0.001, len(idx))))
            out[s] = pd.DataFrame({"open": c, "high": c * 1.001, "low": c * 0.999, "close": c, "volume": 1e5}, index=idx)
        _SMOKE[key] = out
    return _SMOKE[key]


INTRADAY_SYMBOLS = ["SPY", "QQQ", "IWM", "DIA", "XLK", "XLF", "SMH", "TLT", "GLD", "TQQQ", "UPRO", "SSO", "QLD"]


def _mutate_intraday(t: dict, rng: random.Random, max_lev: int) -> tuple[dict, list[str]] | None:
    """Variation of an intraday idea: other settings, another liquid ETF, or a neighbouring bar size in the
    same third of the mix (minute stays minute, hourly stays hourly)."""
    e = {k: t[k] for k in ("family", "rule", "symbols", "timeframe", "flat_overnight", "params", "source", "url", "why",
                           "summary") if k in t}
    e["params"], e["symbols"] = dict(e.get("params") or {}), list(e["symbols"])
    changes = []
    for _ in range(rng.randint(1, 3)):
        kind = rng.choice(["num", "num", "symbol", "timeframe"])
        if kind == "num":
            nums = [k for k, v in e["params"].items() if isinstance(v, (int, float)) and not isinstance(v, bool) and v != 0]
            if not nums:
                continue
            k = rng.choice(nums)
            cur = e["params"][k]
            new = cur * rng.choice([0.5, 0.7, 0.8, 1.25, 1.5, 2.0])
            new = max(1, int(round(new))) if isinstance(cur, int) else round(new, 4)
            if k == "direction" or new == cur:
                continue
            e["params"][k] = new
            changes.append(f"{k} {cur} -> {new}")
        elif kind == "symbol":
            opts = [x for x in INTRADAY_SYMBOLS if x not in e["symbols"] and LEVERAGE.get(x, 1) <= max_lev]
            new = rng.choice(opts)
            changes.append(f"{e['symbols'][0]} -> {new}")
            e["symbols"] = [new]
        else:
            same = [tf for tf in (backlog.MINUTE_TFS if e["timeframe"] in backlog.MINUTE_TFS else backlog.HOURLY_TFS)
                    if tf != e["timeframe"]]
            new = rng.choice(same)
            changes.append(f"{e['timeframe']} -> {new} bars")
            e["timeframe"] = new
    return (e, changes) if changes else None


def refill(seed: int | None = None, entries: list[dict] | None = None, seen: set[str] | None = None,
           want: dict[str, int] | None = None) -> list:
    """Per third of the testing mix (minute / hourly / daily), top the queue back up to its share of
    refill_to when it has fallen below its share of refill_below. The laptop tester passes its own `entries`,
    `seen` signatures and `want` counts: then nothing is saved and the new ideas themselves are returned."""
    cfg = _cfg()
    own = entries is not None
    entries = list(entries) if own else backlog.load()
    if not entries:
        return []
    mix = settings().get("research_queue", {}).get("mix", {"daily": 1, "hourly": 1, "minute": 1})
    tot = sum(mix.values()) or 1
    rng = random.Random(seed if seed is not None else date.today().toordinal() * 7919 + len(entries))
    equity = [x for x in EQUITY if LEVERAGE.get(x, 1) <= cfg["max_lev"]]
    if seen is not None:   # the laptop tester's own queue
        seen = set(seen)
        names = {e["name"] for e in entries}
        next_id = max(e.get("id", 0) for e in entries) + 1
    else:                  # the repo backlog: archived ideas included, so nothing is queued twice
        seen, names, top_id = backlog.taken()
        seen |= {signature(e) for e in entries}
        names |= {e["name"] for e in entries}
        next_id = max([top_id] + [e.get("id", 0) for e in entries]) + 1
    today = date.today().isoformat()
    added = []

    def weight(e):  # ideas closest to beating the market are picked most often
        r = e.get("result") or {}
        x = r.get("excess_cagr")
        return max(0.05, 1.0 + 10 * x) if x is not None else max(0.05, 0.3 + (r.get("sharpe") or 0) * 0.3)

    for b, share in mix.items():
        queued = sum(1 for e in entries if e.get("status") == "queued" and backlog.bucket(e) == b
                     and e.get("leverage", 1) <= cfg["max_lev"])
        if not own and (share <= 0 or queued >= cfg["refill_below"] * share / tot):
            continue
        need = want.get(b, 0) if want is not None else int(cfg["refill_to"] * share / tot) - queued
        if need <= 0:
            continue
        templates = [e for e in entries if e["family"] != "blend" and backlog.bucket(e) == b]
        tested = [e for e in templates if (e.get("result") or {}).get("sharpe") is not None]
        pool = tested or templates
        if not pool:
            continue
        weights = [weight(e) for e in pool]
        market = None if b != "daily" else _smoke_market(sorted({s for e in pool for s in e["symbols"]} | set(EQUITY) | set(SAFE)))
        n_b, tries = 0, 0
        while n_b < need and tries < need * 6:
            tries += 1
            t = rng.choices(pool, weights=weights)[0]
            m = _mutate_intraday(t, rng, cfg["max_lev"]) if t.get("timeframe") else _mutate(t, rng, equity)
            if not m:
                continue
            e, changes = m
            traded = e.get("trade_symbols") or e["symbols"]
            lev = max([LEVERAGE.get(x, 1) for x in traded] + [1])
            if lev > cfg["max_lev"]:
                continue
            sg = signature(e)
            if sg in seen or not (_intraday_ok(e) if e.get("timeframe") else _runs_ok({**e, "parent": t["name"]}, market)):
                continue
            seen.add(sg)
            name = f"auto{next_id}_{e['family']}" + (f"_{e['timeframe']}" if e.get("timeframe") else "")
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
            added.append(e if own else name)
            next_id += 1
            n_b += 1
    if not own:
        backlog.save(entries)
    return added


def random_blends(n: int | None = None, seed: int | None = None, entries: list[dict] | None = None,
                  seen: set[str] | None = None) -> list:
    """Jaylen, 2026-12-09: "randomly combine a bunch of the strats to see if it works". Each run queues `n`
    random equal-weight or equal-risk blends of 2-4 tested ideas that beat (or nearly beat) SPY. Averaging
    several market-beating timing rules keeps most of the return but smooths drawdowns and crash days, which
    is exactly where most SPY-beaters fail. Queued first; every blend counts as a trial in the luck check."""
    rq = settings().get("research_queue", {})
    n = rq.get("random_blends_per_run", 150) if n is None else n
    max_lev = rq.get("max_etf_leverage", 1)
    own = entries is not None               # laptop tester: see refill()
    entries = list(entries) if own else backlog.load()
    pool = [e for e in entries if e["family"] != "blend" and not e.get("timeframe")
            and (e.get("result") or {}).get("excess_cagr") is not None
            and e["result"]["excess_cagr"] > -0.02 and (e["result"].get("sharpe") or 0) >= 0.5
            and e.get("leverage", 1) <= max_lev]
    if n <= 0 or len(pool) < 2:
        return []
    rng = random.Random(seed if seed is not None else date.today().toordinal() * 31 + len(entries))
    # better parts are picked more often: return above SPY plus Sharpe, minus drawdown beyond 20%
    w = [max(0.05, 5 * e["result"]["excess_cagr"] + e["result"]["sharpe"] - 3 * max(0, -e["result"].get("max_drawdown", 0) - 0.2))
         for e in pool]
    if seen is not None:   # the laptop tester's own queue
        seen = set(seen)
        names = {e["name"] for e in entries}
        next_id = max(e.get("id", 0) for e in entries) + 1
    else:                  # the repo backlog: archived ideas included, so nothing is queued twice
        seen, names, top_id = backlog.taken()
        seen |= {signature(e) for e in entries}
        names |= {e["name"] for e in entries}
        next_id = max([top_id] + [e.get("id", 0) for e in entries]) + 1
    market = _smoke_market(sorted({s for e in pool for s in e["symbols"]} | {"SPY"}))
    today = date.today().isoformat()
    added, tries = [], 0
    while len(added) < n and tries < n * 8:
        tries += 1
        k = rng.choice([2, 2, 3, 3, 4])
        parts_e = []
        for _ in range(k * 3):
            c = rng.choices(pool, weights=w)[0]
            if c["name"] not in {p["name"] for p in parts_e} and c["family"] not in {p["family"] for p in parts_e}:
                parts_e.append(c)
            if len(parts_e) == k:
                break
        if len(parts_e) < 2:
            continue
        parts = [{k2: x.get(k2) for k2 in ("family", "symbols", "params", "overlays", "trade_symbols")} for x in parts_e]
        rp = rng.random() < 0.5
        syms = list(dict.fromkeys(s for x in parts for s in x["symbols"]))
        trade = list(dict.fromkeys(s for x in parts for s in (x.get("trade_symbols") or x["symbols"])))
        e = {"family": "blend", "symbols": syms, "trade_symbols": trade, "overlays": [],
             "params": {"parts": parts, "risk_parity": rp}}
        sg = signature(e)
        if sg in seen or not _runs_ok({**e, "parent": "random blend"}, market):
            continue
        seen.add(sg)
        name = f"mix{next_id}_{'_'.join(x['family'][:6] for x in parts_e)}"
        if name in names:
            continue
        lev = max([LEVERAGE.get(s, 1) for s in trade] + [1])
        e.update(id=next_id, name=name, added=today, status="queued", priority=0, origin="random_blend",
                 core_idea="blend", parents=[x["name"] for x in parts_e], generation=1,
                 summary=f"Random {'equal-risk' if rp else 'equal-weight'} blend of {len(parts_e)} market-beating ideas: "
                         + "; ".join(x["name"] for x in parts_e) + ".",
                 why="averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days",
                 source="Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)", url="")
        if lev > 1:
            e["leverage"] = lev
        entries.append(e)
        names.add(name)
        added.append(e if own else name)
        next_id += 1
    if not own:
        backlog.save(entries)
    return added
