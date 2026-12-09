"""The idea space (Jaylen, 2026-12-09): "start looking for up to a million strats about literally anything, take
the top 10k most common, slightly adjust ... make sure that you are always testing new ideas, not recycled".

Every published rule configuration in the backlog (a family with its source's settings, or an intraday rule) is a
*base*. The space is every base crossed with four axes:

    market   another ETF (single-ETF rules) or another universe (rotation rules); intraday: another liquid ETF
    setting  one setting moved a small step (x0.6, x0.8, x1.25, x1.6), a switch flipped, or another option that
             the rule is known to take (e.g. another moving-average type or chart pattern)
    exit     one exit or sizing overlay (trailing/chandelier stop, time exit, break-even, vol target, ...)
    bars     intraday only: another bar size in the same third of the testing mix

That is several million distinct ideas (`size()` counts them). They are drawn in two tiers:

1. The *common* tier: bases on their most-traded markets, unchanged, ranked by how common the rule is (how many
   published sources and category lists use it) and how liquid the market is. The top `top_common` (10,000) are
   queued in rank order first.
2. *Slight adjustments*: one or two axis changes to a base, picking bases whose tests came closest to beating SPY
   most often.

Nothing is ever recycled: every idea is fingerprinted (`evolve.signature`) and skipped if the backlog, the archive
or the MacBook tester has ever seen that fingerprint. Each new idea must also run cleanly on random data. All of them
count as trials in the deflated-Sharpe luck check, the same as every other idea.
"""
from __future__ import annotations

import gzip
import inspect
import json
import random
from collections import Counter
from datetime import date

from . import backlog
from .config import settings
from .evolve import SYMBOL_PARAMS, signature
from .families import FAMILIES
from .universes import LEVERAGE, U

# most liquid first: the common tier uses the first few, adjustments use all of them
MARKETS = ["SPY", "QQQ", "IWM", "DIA", "XLK", "SMH", "XLF", "XLE", "XLV", "XLY", "XLI", "XLP", "XLU", "XLB", "EFA",
           "EEM", "GLD", "TLT", "IEF", "HYG", "VNQ", "MDY", "XBI", "KRE", "SSO", "QLD", "UPRO", "TQQQ"]
COMMON_MARKETS = 6
INTRADAY_MARKETS = ["SPY", "QQQ", "IWM", "DIA", "XLK", "XLF", "SMH", "TLT", "GLD", "TQQQ", "UPRO", "SSO", "QLD"]
UNIVERSES = [k for k, v in U.items() if len(v) >= 4]
EXITS = ["vol_target", "market_trend", "crash_vol", "chandelier", "time_exit", "breakeven", "atr_filter",
         "atr_size", "kelly", "scale_out"]
STEPS = (0.6, 0.8, 1.25, 1.6)
SKIP = {"d", "reset", "data", "direction"} | SYMBOL_PARAMS
SLOW_AT_1M = {"dev_poc", "pa_volume_profile", "value_area"}   # too slow on 1-minute bars over 10 years
ORIGINS_SKIPPED = {"autogen", "evolve", "network", "random_blend", "laptop", "ideaspace"}


def _cfg() -> dict:
    c = settings().get("research_queue", {}).get("idea_space", {}) or {}
    return {"per_run": c.get("per_run", 600), "top_common": c.get("top_common", 10000),
            "max_queued": c.get("max_queued", 20000), "max_lev": settings().get("research_queue", {}).get("max_etf_leverage", 1)}


def _key(e: dict) -> str:
    return json.dumps([e.get("rule") or e["family"], e.get("params") or {}], sort_keys=True, default=str)


def laptop_signatures() -> set[str]:
    """Fingerprints of everything the MacBook tester has tested (its result files in state/laptop/)."""
    from .config import STATE_DIR
    out = set()
    for p in sorted((STATE_DIR / "laptop" / "batches").glob("*.jsonl.gz")):
        try:
            with gzip.open(p, "rt") as fh:
                out |= {json.loads(x).get("sig") for x in fh if x.strip()}
        except (OSError, ValueError):
            continue
    out.discard(None)
    return out


def archived_seeds() -> list[dict]:
    """Published seed ideas the archive moved out of the backlog (rejected, not notable). They stay bases: a rule
    that failed on one market with one setting can still be varied."""
    from .archive import ARCHIVE_DIR
    out = []
    for p in sorted(ARCHIVE_DIR.glob("*.jsonl.gz")):
        try:
            with gzip.open(p, "rt", encoding="utf-8") as fh:
                for line in fh:
                    d = json.loads(line)
                    e = d.get("entry") or {}
                    if e.get("family") and e.get("origin") not in ORIGINS_SKIPPED and e["family"] != "blend":
                        out.append(e)
        except (OSError, ValueError):
            continue
    return out


# ------------------------------------------------------------------ bases and their axes
class Base:
    """One published rule configuration and the ways it can be varied."""

    def __init__(self, e: dict, popularity: float, options: dict):
        self.e = {k: e[k] for k in ("family", "rule", "symbols", "trade_symbols", "params", "overlays", "timeframe",
                                    "flat_overnight", "core_idea", "source", "url", "why", "summary") if k in e}
        self.e["params"] = dict(self.e.get("params") or {})
        self.e["overlays"] = list(self.e.get("overlays") or [])
        self.intraday = bool(e.get("timeframe"))
        self.popularity = popularity
        self.score = 0.0
        p = self.e["params"]
        syms = list(e["symbols"])
        if self.intraday:
            self.kind = "intraday"
            self.markets = [syms] + [[m] for m in INTRADAY_MARKETS if [m] != syms]
        elif e.get("trade_symbols") or any(k in p for k in SYMBOL_PARAMS):
            self.kind, self.markets = "fixed", [syms]
        elif len(syms) == 1:
            self.kind = "single"
            self.markets = [syms] + [[m] for m in MARKETS if m != syms[0]]
        elif len(syms) >= 3:
            self.kind = "universe"
            self.markets = [syms] + [list(U[k]) for k in UNIVERSES if sorted(U[k]) != sorted(syms)]
        else:
            self.kind, self.markets = "fixed", [syms]
        self.settings = [None] + self._setting_changes(options)
        self.exits = [None] if self.intraday else [None] + [x for x in EXITS if x not in self.e["overlays"]]
        if self.intraday:
            tfs = backlog.MINUTE_TFS + backlog.HOURLY_TFS     # any bar size; the bucket follows the bar size
            self.bars = [e["timeframe"]] + [t for t in tfs if t != e["timeframe"]
                                             and not (t == "1m" and e.get("rule") in SLOW_AT_1M)]
        else:
            self.bars = [None]

    def _setting_changes(self, options: dict) -> list[tuple[str, object]]:
        p = self.e["params"]
        if self.intraday:
            from .intraday_rules import RULES
            fn = RULES.get(self.e.get("rule"))
            defaults = {}
            try:   # pa_* wrappers forward to the daily family, whose defaults are the real ones
                base = self.e["rule"][3:] if self.e["rule"].startswith("pa_") else None
                src = FAMILIES.get(base) or fn
                defaults = {k: v.default for k, v in inspect.signature(src).parameters.items()
                            if v.default is not inspect.Parameter.empty}
            except (TypeError, ValueError):
                pass
        else:
            defaults = {k: v.default for k, v in inspect.signature(FAMILIES[self.e["family"]]).parameters.items()
                        if v.default is not inspect.Parameter.empty}
        out = []
        for k, dv in defaults.items():
            if k in SKIP:
                continue
            cur = p.get(k, dv)
            if isinstance(cur, bool):
                if k in ("short", "long_only", "confirm", "require_fvg", "weekly"):
                    out.append((k, not cur))
            elif isinstance(cur, (int, float)) and cur != 0:
                for s in STEPS:
                    new = cur * s
                    if isinstance(cur, int):
                        new = max(1, int(round(new)))
                    elif 0 < cur < 1:
                        new = round(min(0.99, max(0.005, new)), 4)
                    else:
                        new = round(new, 4)
                    if new != cur and (k, new) not in out:
                        out.append((k, new))
            elif isinstance(cur, str):
                for v in sorted(options.get((self.e.get("rule") or self.e["family"], k), ())):
                    if v != cur:
                        out.append((k, v))
        return out

    def size(self) -> int:
        return len(self.markets) * len(self.settings) * len(self.exits) * len(self.bars)

    def make(self, m: int = 0, s: int = 0, x: int = 0, b: int = 0) -> tuple[dict, list[str]]:
        e = json.loads(json.dumps(self.e))
        changes = []
        if m:
            e["symbols"] = list(self.markets[m])
            changes.append(f"market {'/'.join(self.markets[0][:4])} -> {'/'.join(e['symbols'][:4])}"
                           + ("..." if len(e["symbols"]) > 4 else ""))
        if s:
            k, v = self.settings[s]
            changes.append(f"{k} {e['params'].get(k, 'default')} -> {v}")
            e["params"][k] = v
        if x:
            e["overlays"] = e["overlays"] + [self.exits[x]]
            changes.append(f"+ {self.exits[x].replace('_', ' ')} exit")
        if b:
            changes.append(f"{e['timeframe']} -> {self.bars[b]} bars")
            e["timeframe"] = self.bars[b]
        return e, changes


def bases(entries: list[dict], archive: bool = True) -> list[Base]:
    """One Base per distinct published rule configuration, scored by how common the rule is."""
    if archive:
        names = {x["name"] for x in entries}
        entries = list(entries) + [e for e in archived_seeds() if e["name"] not in names]
    seeds = [e for e in entries if e.get("origin") not in ORIGINS_SKIPPED and e["family"] != "blend"
             and not e["name"].startswith(("lap_", "auto", "ix", "ml_", "user_"))]
    sources: dict = {}
    for e in seeds:
        sources.setdefault(e.get("rule") or e["family"], set()).add((e.get("source") or "")[:60])
    fam_count = Counter({k: len(v) for k, v in sources.items()})
    lists = Counter()                      # rules named in Jaylen's category lists count extra: those are the common ones
    for e in seeds:
        if e.get("category_list"):
            lists[e.get("rule") or e["family"]] = 1
    options: dict = {}
    for e in seeds:
        for k, v in (e.get("params") or {}).items():
            if isinstance(v, str) and k not in SKIP:
                options.setdefault((e.get("rule") or e["family"], k), set()).add(v)
    results: dict = {}
    for e in entries:
        r = e.get("result") or {}
        if r.get("sharpe") is not None:
            k = _key(e)
            x = r.get("excess_cagr")
            w = max(0.05, 1.0 + 10 * x) if x is not None else max(0.05, 0.3 + (r.get("sharpe") or 0) * 0.3)
            results[k] = max(results.get(k, 0), w)
    out, seen_keys = [], set()
    for e in seeds:
        if e.get("timeframe") and not e.get("rule"):
            continue
        if not e.get("timeframe") and e["family"] not in FAMILIES:
            continue
        k = _key(e) + json.dumps(sorted(e["symbols"]))
        if k in seen_keys:
            continue
        seen_keys.add(k)
        fam = e.get("rule") or e["family"]
        b = Base(e, fam_count[fam] + 2 * lists[fam] + (1 if not e.get("params") else 0), options)
        b.score = results.get(_key(e), 0.3)
        out.append(b)
    return out


def size(entries: list[dict] | None = None, archive: bool = True) -> int:
    """How many distinct ideas the space holds (before removing ones already tested)."""
    return sum(b.size() for b in bases(entries if entries is not None else backlog.load(), archive))


def common_tier(bs: list[Base], top: int) -> list[tuple[Base, int]]:
    """The `top` most common ideas: each base on its own and its most-traded markets, unchanged. Rules take turns
    (round robin, most common rule first) so one rule with many settings can't fill the tier: first every rule's
    best-known setting on its main market, then the next setting or the next most liquid market, and so on."""
    by_rule: dict = {}
    for b in bs:
        by_rule.setdefault(b.e.get("rule") or b.e["family"], []).append(b)
    cands = []
    for rule, group in by_rule.items():
        group.sort(key=lambda b: (-b.score, -b.popularity))
        for r, b in enumerate(group):
            n_m = min(len(b.markets), COMMON_MARKETS if b.kind in ("single", "intraday") else 3)
            for m in range(n_m):
                cands.append((r + m, -group[0].popularity, rule, r, m, b))
    cands.sort(key=lambda t: t[:5])
    return [(t[5], t[4]) for t in cands[:top]]


# ------------------------------------------------------------------ drawing new ideas
def draw(entries: list[dict] | None = None, seen: set[str] | None = None, want: dict[str, int] | None = None,
         seed: int | None = None, have: set[str] | None = None) -> list:
    """Queue new, never-tested ideas from the space. Repo mode (no arguments): adds `per_run` ideas split across the
    testing mix and saves the backlog. Laptop mode (entries/seen/want given): returns the new ideas, saves nothing;
    `have` = the tickers it has prices for (ideas needing others are skipped)."""
    from .autogen import _intraday_ok
    from .evolve import _runs_ok, _smoke_market
    cfg = _cfg()
    own = entries is not None
    entries = list(entries) if own else backlog.load()
    if not entries:
        return []
    if seen is not None:
        seen = set(seen) | {signature(e) for e in entries}
        names = {e["name"] for e in entries}
        next_id = max(e.get("id", 0) for e in entries) + 1
    else:
        seen, names, top_id = backlog.taken()
        seen |= {signature(e) for e in entries} | laptop_signatures()
        names |= {e["name"] for e in entries}
        next_id = max([top_id] + [e.get("id", 0) for e in entries]) + 1
    if want is None:
        queued = sum(1 for e in entries if e.get("status") == "queued")
        if queued >= cfg["max_queued"]:
            return []
        mix = settings().get("research_queue", {}).get("mix", {"daily": 1, "hourly": 1, "minute": 1})
        tot = sum(mix.values()) or 1
        want = {k: int(cfg["per_run"] * v / tot) for k, v in mix.items() if v > 0}
    rng = random.Random(seed if seed is not None else date.today().toordinal() * 104729 + len(entries))
    bs = bases(entries)
    today = date.today().isoformat()
    added: list = []
    market = None

    def bucket_of(b: Base, bi: int = 0) -> str:
        return backlog.bucket({"timeframe": b.bars[bi]} if b.intraday else {})

    def accept(b: Base, e: dict, changes: list[str], tier: str) -> bool:
        nonlocal next_id, market
        traded = e.get("trade_symbols") or e["symbols"]
        lev = max([LEVERAGE.get(x, 1) for x in traded] + [1])
        if lev > cfg["max_lev"]:
            return False
        if have is not None and not set(e["symbols"]) <= have:
            return False
        sg = signature(e)
        if sg in seen:
            return False
        seen.add(sg)                                   # a broken idea is not retried either
        if e.get("timeframe"):
            ok = _intraday_ok(e)
        else:
            if market is None:
                market = _smoke_market(sorted(set(MARKETS) | {s for u in UNIVERSES for s in U[u]}
                                              | {s for x in bs for s in x.e["symbols"]}))
            missing = [s for s in e["symbols"] if s not in market.close.columns]
            ok = not missing and _runs_ok({**e, "parent": "idea space"}, market)
        if not ok:
            return False
        name = f"ix{next_id}_{e.get('rule') or e['family']}" + (f"_{e['timeframe']}" if e.get("timeframe") else "")
        if name in names:
            return False
        what = "common idea" if tier == "common" else "slight adjustment"
        e.update(id=next_id, name=name, added=today, status="queued", priority=3, origin="ideaspace",
                 idea_tier=tier, summary=f"{b.e.get('summary', '').split(' | ')[0].rstrip('.')} | {what}"
                 + (f": {'; '.join(changes)}" if changes else "") + ".")
        e.setdefault("core_idea", e.get("rule") and f"intraday_{e['rule']}" or e["family"])
        if lev > 1:
            e["leverage"] = lev
        entries.append(e)
        names.add(name)
        added.append(e if own else name)
        next_id += 1
        return True

    for bk, n in want.items():
        if n <= 0:
            continue
        # bases that can produce an idea in this third of the mix, with the bar sizes that put them there
        mine, fits = [], {}
        for b in bs:
            ok = [i for i in range(len(b.bars)) if bucket_of(b, i) == bk]
            if ok:
                mine.append(b)
                fits[id(b)] = ok
        if not mine:
            continue
        got, per_rule = 0, Counter()
        cap = max(3, n // 8)          # no single rule may take more than 1/8 of a bucket's share per run

        def take(b, e, ch, tier):
            rule = b.e.get("rule") or b.e["family"]
            if per_rule[rule] >= cap:
                return 0
            if accept(b, e, ch, tier):
                per_rule[rule] += 1
                return 1
            return 0

        # 1) the common tier, in rank order, until half of this bucket's share is used
        for b, m in common_tier(mine, cfg["top_common"]):
            if got >= n // 2:
                break
            e, ch = b.make(m=m, b=fits[id(b)][0])
            got += take(b, e, ch, "common")
        # 2) slight adjustments of the bases that did best, one or two axis changes
        weights = [b.score for b in mine]
        tries = 0
        while got < n and tries < n * 30:
            tries += 1
            b = rng.choices(mine, weights=weights)[0]
            axes = {"m": len(b.markets), "s": len(b.settings), "x": len(b.exits)}
            live = [a for a, k in axes.items() if k > 1]
            fit = fits[id(b)]
            if len(fit) > 1 or fit[0] != 0:
                live.append("b")
            if not live:
                continue
            pick = rng.sample(live, min(len(live), 1 if rng.random() < 0.7 else 2))
            idx = {a: (rng.randrange(1, axes[a]) if a in pick else 0) for a in axes}
            idx["b"] = rng.choice(fit) if "b" in pick else fit[0]
            if idx["m"] == 0 and b.kind in ("single", "intraday") and rng.random() < 0.5:
                idx["m"] = rng.randrange(0, min(len(b.markets), COMMON_MARKETS))
            e, ch = b.make(idx["m"], idx["s"], idx["x"], idx["b"])
            got += take(b, e, ch, "adjusted")
    if not own:
        backlog.save(entries)
    return added
