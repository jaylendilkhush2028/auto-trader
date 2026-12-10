"""Research sprints, every 6 hours (were 2-hourly; Jaylen chose 6 on 2026-12-10 to save weekly usage) (Jaylen, 2026-12-09: "make 3 categories to target ... shoot hundreds of strats in the
categories ... a report every 2 hours ... in the next hour make 10 percent of all the strats tested ones under
this new category, literally anything you think will work").

One sprint = one 6-hour cycle (the timed part is the first 2 hours below), started by a scheduled Claude session (`python -m autotrader sprint run`):

1. Report on the previous sprint (reports/sprints/<id>.md): its categories, how many of its ideas were queued
   and tested, the best results, any passes, and how big a share of the second hour's tests its new category got.
2. Hour 1: pick 3 target categories from the near-miss data (the 2 whose best tested ideas came closest to
   passing, plus the least-explored one; categories used in the last `avoid_recent` sprints are skipped) and
   queue hundreds of NEW variations in each (settings, ETFs, overlays, bar sizes of their best tested ideas).
   Every variation is checked to run, de-duplicated by signature against everything ever queued or tested
   (backlog, archive, laptop results), and counts as a trial in the luck check like everything else.
3. Hour 2: the session invents a brand-new category (a new rule in autotrader/sprint_families.py). Its ideas are
   queued with `hold_until` = start + 60 min and `share` = 0.10: from then until `share_until` (start + 120 min)
   the laptop tester and the pipeline fill 10% of every batch with them, and the rest with everything else.

Daily ideas are tested by the MacBook tester within minutes; hourly/minute ideas wait for the next Actions run.
Pass rules are the pipeline's own; nothing here changes a threshold.
"""
from __future__ import annotations

import gzip
import json
import math
import random
from datetime import datetime, timedelta, timezone

from . import autogen, backlog
from .config import ROOT, STATE_DIR, settings
from .evolve import _runs_ok, _smoke_market, signature
from .families import FAMILIES
from .universes import LEVERAGE

DIR = ROOT / "research" / "sprints"
LOG = DIR / "sprints.jsonl"
REPORTS = ROOT / "reports" / "sprints"
FMT = "%Y-%m-%dT%H:%M:%SZ"

# Each category: daily rule families + intraday rules (intraday_rules.RULES keys). Families added later and not
# listed here fall into "other"; categories invented by sprints come from sprint_families.NEW_CATEGORIES.
BASE_CATEGORIES: dict[str, dict] = {
    "mean_reversion": {
        "families": ["keltner_reversion", "ou_reversion", "rsi_failure_swing", "bollinger_rule", "osc_rule",
                     "ibs_reversion", "ibs_rsi_combo", "rsi_reversion", "cumulative_rsi", "double_seven",
                     "three_day_lows", "down_streak", "pctb_reversion", "zscore_reversion", "stochastic_reversion",
                     "williams_r", "lower_band_touch", "weekly_low_reversion", "gap_down_reversion",
                     "vol_spike_reversion", "capitulation", "turnaround_tuesday", "pullback_in_trend"],
        "rules": ["pa_keltner_reversion", "pa_rsi_failure_swing", "pa_bollinger_rule", "pa_osc_rule", "dev_poc", "gap_fade", "vwap_bands"]},
    "pairs_stat_arb": {
        "families": ["kalman_pairs",
                     "pairs_ols", "pairs_reversion", "stat_arb_residual", "ratio_regime", "lead_lag"], "rules": []},
    "breakouts_orb": {
        "families": ["atr_rule", "bar_breakout",
                     "donchian", "bollinger_breakout", "keltner_breakout", "nr7_breakout", "bb_squeeze",
                     "breakout_volume", "breakout_retest"],
        "rules": ["pa_atr_rule", "pa_bar_breakout", "gap_and_go", "hod_breakout", "ib_breakout", "opening_drive", "orb", "noise_area", "vol_breakout", "pdhl", "pa_bb_squeeze", "pa_breakout_volume",
                  "pa_breakout_retest"]},
    "trend_following": {
        "families": ["kalman_trend", "ma_rule", "parabolic_sar", "elder_ray", "rsi_range_shift",
                     "sma_trend", "sma_cross", "sma_switch", "sma_band", "ema_cross", "ema_trend", "macd_cross",
                     "macd_trend", "adx_trend", "supertrend", "ichimoku", "regression_trend", "efficiency_trend",
                     "trend_ensemble", "tsmom", "regression_channel", "channel_position"],
        "rules": ["pa_ma_rule", "pa_parabolic_sar", "pa_elder_ray", "pa_rsi_range_shift", "momentum_last", "vwap_trend", "pa_adx_trend", "pa_ema_cross", "pa_ema_trend", "pa_macd_cross",
                  "pa_supertrend", "pa_ichimoku", "pa_regression_channel"]},
    "cross_sectional_momentum": {
        "families": ["xs_momentum", "xs_riskadj_momentum", "xs_13612w", "xs_52w_high", "xs_frog_in_pan",
                     "xs_residual_momentum", "xs_momentum_acceleration", "xs_momentum_trend_gate",
                     "generalized_momentum", "relative_strength_switch", "cross_asset_tsmom"], "rules": []},
    "factor_anomalies": {
        "families": ["xs_low_vol", "xs_low_max", "xs_long_term_reversal", "xs_reversal", "xs_ma_distance",
                     "same_month_seasonality"], "rules": []},
    "tactical_allocation": {
        "families": ["canary_aa", "protective_aa", "vigilant_aa", "risk_parity_trend", "min_variance_trend",
                     "drawdown_control", "trend_and_vol"], "rules": []},
    "volatility_regime": {
        "families": ["vrp_switch",
                     "vix_term_structure", "vol_regime", "breadth_regime", "breadth_scaled",
                     "stock_bond_corr_regime"], "rules": []},
    "calendar_seasonal": {
        "families": ["turn_of_month", "day_of_week", "fomc_cycle", "macro_announcement", "mid_month_payday",
                     "month_end_rebalance_flow", "opex_week", "seasonal_switch"],
        "rules": ["periodicity", "overnight_hold"]},
    "chart_patterns": {
        "families": ["chart_pattern", "flag_pattern", "harmonic", "rounding", "fib_rule", "wyckoff", "vsa_signal",
                     "volume_profile"],
        "rules": ["pa_chart_pattern", "pa_flag_pattern", "pa_harmonic", "pa_rounding", "pa_fib_rule", "pa_wyckoff",
                  "pa_vsa_signal"]},
    "statistical_ml": {
        "families": ["bayes_updown", "hmm_regime", "markov_chain", "q_learning", "wf_model"], "rules": []},
    "price_action_smc": {
        "families": ["ict_2022", "ict_zone", "liquidity_pool", "smt_divergence", "weekly_profile",
                     "candle_pattern", "demand_zone", "displacement", "fvg_retrace", "liquidity_sweep",
                     "market_structure", "order_block", "premium_discount", "structure_block", "sr_bounce",
                     "trendline", "rsi_divergence", "grid_ladder"],
        "rules": ["pa_ict_2022", "pa_ict_zone", "pa_liquidity_pool", "judas_swing", "silver_bullet", "power_of_three", "value_area", "pa_candle_pattern",
                  "pa_demand_zone", "pa_displacement", "pa_fvg_retrace", "pa_liquidity_sweep", "pa_market_structure",
                  "pa_order_block", "pa_premium_discount", "pa_structure_block", "pa_sr_bounce", "pa_trendline",
                  "pa_rsi_divergence", "pa_grid_ladder"]},
}


def cfg() -> dict:
    return {"categories": 3, "avoid_recent": 2, "per_category_min": 300, "per_category_max": 3000,
            "per_category_hourly_share": 0.25, "intraday_per_category": 100, "new_category_share": 0.10,
            "new_category_min": 200, "new_category_max": 6000, "templates": 60, **settings().get("sprint", {})}


def now_utc() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


# ------------------------------------------------------------------ categories
def categories() -> dict[str, dict]:
    from .sprint_families import NEW_CATEGORIES
    cats = {k: {"families": list(v["families"]), "rules": list(v.get("rules", []))} for k, v in BASE_CATEGORIES.items()}
    for k, v in NEW_CATEGORIES.items():
        cats[k] = {"families": list(v["families"]), "rules": list(v.get("rules", [])), "invented": v.get("sprint")}
    used = {f for c in cats.values() for f in c["families"]}
    cats["other"] = {"families": sorted(f for f in FAMILIES if f not in used and f != "blend"), "rules": []}
    return cats


def _lookup() -> dict[str, str]:
    out = {}
    for name, c in categories().items():
        for f in c["families"]:
            out.setdefault(f, name)
        for r in c["rules"]:
            out.setdefault("rule:" + r, name)
    return out


def category_of(e: dict, lookup: dict | None = None) -> str:
    lookup = lookup or _lookup()
    if e.get("family") == "blend":
        return "blend"
    if e.get("timeframe"):
        return lookup.get("rule:" + str(e.get("rule")), "other")
    return lookup.get(e.get("family", ""), "other")


# ------------------------------------------------------------------ data sources
def score(r: dict) -> float:
    """How close a result came to the pass rules' three key numbers (Sharpe >= 1, max drawdown <= 20%, return
    above SPY): 0 = meets all three, more negative = further away. Missing the market comparison counts as 1."""
    x = r.get("excess_cagr")
    return -(2 * max(0.0, 1 - (r.get("sharpe") or 0)) + 5 * max(0.0, -(r.get("max_drawdown") or 0) - 0.2)
             + (10 * max(0.0, -x) if x is not None else 1.0))


def laptop_records(since: datetime | None = None) -> list[dict]:
    """Every result the MacBook tester has pushed (state/laptop/batches), optionally only files written since."""
    out = []
    cut = (since - timedelta(hours=2)).strftime("%Y%m%dT%H%M%S") if since else ""
    for p in sorted((STATE_DIR / "laptop" / "batches").glob("*.jsonl.gz")):
        if p.name[:15] < cut:
            continue
        for line in gzip.decompress(p.read_bytes()).decode().splitlines():
            if line.strip():
                out.append(json.loads(line))
    return out


def _family_from_name(name: str) -> str | None:
    """lap_<sig>_<family> and sp<id>_<family>_<n> names carry their family."""
    if name.startswith("lap_"):
        return name.split("_", 2)[2] if name.count("_") >= 2 else None
    return None


def taken(entries: list[dict], lap: list[dict]) -> tuple[set[str], set[str], int]:
    """Signatures, names and the top id of everything ever queued or tested (archive and laptop included)."""
    if hasattr(backlog, "taken"):
        sigs, names, top = backlog.taken()
    else:
        sigs, names, top = set(), set(), 0
    sigs |= {signature(e) for e in entries} | {r["sig"] for r in lap if r.get("sig")}
    names |= {e["name"] for e in entries}
    top = max([top] + [e.get("id", 0) for e in entries])
    return sigs, names, top


def load_log() -> list[dict]:
    if not LOG.exists():
        return []
    return [json.loads(x) for x in LOG.read_text().splitlines() if x.strip()]


def throughput(lap: list[dict], hours: float = 3.0) -> dict:
    """Tests per hour lately: laptop results stamped in the last `hours`, plus Actions pipeline runs."""
    end = now_utc()
    start = (end - timedelta(hours=hours)).strftime(FMT)
    n_lap = sum(1 for r in lap if (r.get("result") or {}).get("tested_at", "") >= start)
    pipe = json.loads((STATE_DIR / "pipeline.json").read_text()) if (STATE_DIR / "pipeline.json").exists() else {}
    n_act = sum(r.get("tested", 0) for r in pipe.get("runs", []) if str(r.get("at", "")) >= start)
    # active = results in the last hour (it pushes every 10 minutes); a laptop that stopped an hour ago is off, so
    # new ideas go to the front of the queue for Actions instead of waiting at the back for the laptop
    recent = (end - timedelta(hours=1)).strftime(FMT)
    active = any((r.get("result") or {}).get("tested_at", "") >= recent for r in lap)
    return {"laptop_per_hour": n_lap / hours, "actions_per_hour": n_act / hours,
            "per_hour": (n_lap + n_act) / hours, "laptop_active": active}


def laptop_active(hours: float = 1.0) -> bool:
    """True when the MacBook tester pushed a result in the last `hours` (it pushes every 10 minutes)."""
    since = now_utc() - timedelta(hours=hours)
    cut = since.strftime(FMT)
    return any((r.get("result") or {}).get("tested_at", "") >= cut for r in laptop_records(since))


LAPTOP_PRIORITY = 5   # sprint daily ideas queued for the laptop (it takes the back of the queue)


# ------------------------------------------------------------------ picking categories
def category_stats(entries: list[dict], lap: list[dict]) -> dict[str, dict]:
    lookup = _lookup()
    by_name = {e["name"]: e for e in entries}
    res: dict[str, list] = {}
    tested: dict[str, int] = {}

    def add(cat, name, r):
        tested[cat] = tested.get(cat, 0) + 1
        res.setdefault(cat, []).append((score(r), name, r))

    seen = set()
    for e in entries:
        r = e.get("result") or {}
        if r.get("sharpe") is not None:
            add(category_of(e, lookup), e["name"], r)
            seen.add(e["name"])
    for r in lap:
        if r.get("error") or r["name"] in seen:
            continue
        e = by_name.get(r["name"]) or r.get("idea") or {"family": _family_from_name(r["name"]) or ""}
        add(category_of(e, lookup), r["name"], r.get("result") or {})
    out = {}
    for cat in categories():
        rows = sorted(res.get(cat, []), key=lambda x: x[0], reverse=True)
        top = rows[:25]
        out[cat] = {"tested": tested.get(cat, 0),
                    "score": sum(x[0] for x in top) / len(top) if len(top) >= 5 else None,
                    "best": {"name": rows[0][1], **{k: rows[0][2].get(k) for k in ("sharpe", "excess_cagr", "max_drawdown")}}
                    if rows else None}
    return out


def pick(entries: list[dict], lap: list[dict], n: int | None = None, history: list[dict] | None = None,
         exclude: set[str] | None = None) -> list[dict]:
    """The 2 categories closest to passing, plus the least-explored one, skipping recently used ones. A category
    needs 20 tested ideas to be picked (its best ones are the starting points for the variations)."""
    c = cfg()
    n = n or c["categories"]
    history = load_log() if history is None else history
    recent = {x for s in history[-c["avoid_recent"]:] for x in s.get("categories", [])}
    stats = category_stats(entries, lap)
    skip = {"blend", "other"} | (exclude or set())   # "other" = leftovers with no rule of its own to vary
    usable = {k: v for k, v in stats.items() if k not in skip and v["tested"] >= 20}
    pool = {k: v for k, v in usable.items() if k not in recent}
    if len(pool) < n:          # too few left: allow recent ones again
        pool = usable
    scored = sorted((k for k in pool if pool[k]["score"] is not None), key=lambda k: pool[k]["score"], reverse=True)
    picks = [{"category": k, "why": f"its best ideas came closest to passing (top-25 distance {abs(pool[k]['score']):.2f}; "
                                   f"best {pool[k]['best']['name']}, Sharpe {pool[k]['best']['sharpe']})"}
             for k in scored[:max(1, n - 1)]]
    rest = sorted((k for k in pool if k not in {p["category"] for p in picks}), key=lambda k: pool[k]["tested"])
    for k in rest[:n - len(picks)]:
        picks.append({"category": k, "why": f"least explored ({pool[k]['tested']} tested so far)"})
    return picks


# ------------------------------------------------------------------ generating ideas
def _lev(e: dict) -> int:
    return max([LEVERAGE.get(s, 1) for s in (e.get("trade_symbols") or e["symbols"])] + [1])


def _finish(e: dict, sid: int, cat: str, next_id: int, today: str, extra: dict) -> dict:
    tf = f"_{e['timeframe']}" if e.get("timeframe") else ""
    e.update(id=next_id, name=f"sp{sid}_{e['family']}_{next_id}{tf}", added=today, status="queued",
             origin="sprint", sprint=sid, sprint_category=cat, **extra)
    e.setdefault("core_idea", e["family"])
    # every backlog idea needs a source and a reason (laptop-made parents, lap_*, carry none)
    if not e.get("source"):
        e["source"] = f"Sprint {sid} variation of tested idea {e.get('parent') or e['family']} (rule: {e['family']})"
    if not e.get("why"):
        e["why"] = f"a nearby setting of a {cat.replace('_', ' ')} rule that came close to passing"
    if _lev(e) > 1:
        e["leverage"] = _lev(e)
    return e


def variants(cat: str, n_daily: int, n_intraday: int, entries: list[dict], lap: list[dict], sigs: set[str],
             names: set[str], next_id: int, sid: int, rng: random.Random, priority_daily: int) -> list[dict]:
    """New variations of the category's best tested ideas. Mutations stack (a variation of a variation) when
    single changes run out, so hundreds of distinct ideas come out of a few dozen good templates."""
    c, lookup = cfg(), _lookup()
    max_lev = settings().get("research_queue", {}).get("max_etf_leverage", 1)
    equity = [x for x in autogen.EQUITY if LEVERAGE.get(x, 1) <= max_lev]
    by_name = {e["name"]: e for e in entries}
    pool = [e for e in entries if e["family"] != "blend" and category_of(e, lookup) == cat]
    pool += [{**r["idea"], "name": r["name"], "result": r.get("result")} for r in lap
             if r.get("idea") and r["name"] not in by_name and r["idea"].get("family") != "blend"
             and category_of(r["idea"], lookup) == cat]
    lap_res = {r["name"]: r.get("result") or {} for r in lap if not r.get("error")}
    for e in pool:          # laptop results for queue ideas that the backlog no longer carries a result for
        if not e.get("result") and e["name"] in lap_res:
            e["result"] = lap_res[e["name"]]
    today = now_utc().date().isoformat()
    out: list[dict] = []
    for intraday, want in ((False, n_daily), (True, n_intraday)):
        group = [e for e in pool if bool(e.get("timeframe")) == intraday]
        if not group or want <= 0:
            continue
        group.sort(key=lambda e: score(e.get("result") or {}) if (e.get("result") or {}).get("sharpe") is not None
                   else -99, reverse=True)
        templates = group[:c["templates"]]
        weights = [math.exp(2 * score(t.get("result") or {})) + 0.01 for t in templates]
        market = None if intraday else _smoke_market(sorted({s for t in templates for s in t["symbols"]}
                                                             | set(autogen.EQUITY) | set(autogen.SAFE) | {"SPY"}))
        made, tries = 0, 0
        while made < want and tries < want * 10:
            tries += 1
            t = rng.choices(templates, weights=weights)[0]
            changes: list[str] = []
            cur = t
            for _ in range(1 + (tries > want * 3) + (tries > want * 6)):
                m = autogen._mutate_intraday(cur, rng, max_lev) if intraday else autogen._mutate(cur, rng, equity)
                if not m:
                    break
                cur, ch = m
                cur = {**t, **cur}
                changes += ch
            if not changes:
                continue
            e = {k: cur[k] for k in ("family", "rule", "symbols", "trade_symbols", "timeframe", "flat_overnight",
                                     "params", "overlays", "source", "url", "why") if k in cur}
            if _lev(e) > max_lev:
                continue
            sg = signature(e)
            if sg in sigs:
                continue
            ok = autogen._intraday_ok(e) if intraday else _runs_ok({**e, "parent": t["name"]}, market)
            if not ok:
                continue
            sigs.add(sg)
            e = _finish(e, sid, cat, next_id, today, {
                "priority": 1 if intraday else priority_daily, "parent": t["name"],
                "generation": t.get("generation", 0) + 1,
                "summary": f"{str(t.get('summary', t['family'])).split(' | ')[0].rstrip('.')} | sprint {sid} "
                           f"({cat}) variation: {'; '.join(changes)}."})
            if e["name"] in names:
                continue
            names.add(e["name"])
            out.append(e)
            next_id += 1
            made += 1
    return out


def new_category_ideas(cat: str, n: int, sigs: set[str], names: set[str], next_id: int, sid: int,
                       rng: random.Random, extra: dict) -> list[dict]:
    """`n` distinct random settings of the invented category's rules (sprint_families.SAMPLERS)."""
    from .sprint_families import NEW_CATEGORIES, SAMPLERS
    info = NEW_CATEGORIES[cat]
    max_lev = settings().get("research_queue", {}).get("max_etf_leverage", 1)
    samplers = [SAMPLERS[f] for f in info["families"] if f in SAMPLERS]
    if not samplers:
        raise ValueError(f"category {cat} has no sampler in sprint_families.SAMPLERS")
    today = now_utc().date().isoformat()
    market, out, tries = None, [], 0
    while len(out) < n and tries < n * 10:
        tries += 1
        e = rng.choice(samplers)(rng)
        if _lev(e) > max_lev:
            continue
        sg = signature(e)
        if sg in sigs:
            continue
        if market is None or not set(e["symbols"]) <= set(market.close.columns):
            market = _smoke_market(sorted(set(e["symbols"]) | {"SPY"} | (set(market.close.columns) if market else set())))
        if not _runs_ok({**e, "parent": cat}, market):
            continue
        sigs.add(sg)
        p = e["params"]
        desc = ", ".join(f"{k}={v}" for k, v in p.items() if not isinstance(v, (list, tuple)))
        e.update(source=info["source"], url=info.get("url", ""), why=info["why"])
        e = _finish(e, sid, cat, next_id, today, {
            **extra, "summary": f"{info['summary'].rstrip('.')} | sprint {sid} new category: {desc}"
                                + (f"; overlays {e['overlays']}" if e["overlays"] else "") + "."})
        if e["name"] in names:
            continue
        names.add(e["name"])
        out.append(e)
        next_id += 1
    return out


# ------------------------------------------------------------------ one sprint
def plan(new_category: str | None, seed: int | None = None, per_category: int | None = None,
         new_n: int | None = None, start: datetime | None = None, save: bool = True) -> dict:
    """Queue a sprint: hundreds of variations in each of 3 picked categories now, and the invented category's
    10% share of the hour after. Returns the sprint record (also appended to research/sprints/sprints.jsonl)."""
    c = cfg()
    start = start or now_utc()
    history = load_log()
    entries = backlog.load()
    used = [int(e["name"][2:].split("_", 1)[0]) for e in entries
            if e.get("origin") == "sprint" and e["name"][2:].split("_", 1)[0].isdigit()]
    sid = max([s["id"] for s in history] + used + [0]) + 1
    lap = laptop_records()
    sigs, names, top = taken(entries, lap)
    rng = random.Random(seed if seed is not None else int(start.timestamp()))
    tp = throughput(lap)
    hourly = tp["per_hour"]
    # daily ideas are tested by the laptop when it runs (Actions works from the other end of the queue)
    daily_rate = tp["laptop_per_hour"] if tp["laptop_active"] else tp["actions_per_hour"]
    per_cat = per_category or int(min(c["per_category_max"], max(c["per_category_min"],
                                                                  c["per_category_hourly_share"] * daily_rate)))
    prio = LAPTOP_PRIORITY if tp["laptop_active"] else 1     # the laptop takes the back of the queue; Actions the front
    skip = {new_category} if new_category else set()
    picks = pick(entries, lap, history=history, exclude=skip)
    new: list[dict] = []
    counts = {}
    kept: list[dict] = []
    while picks:
        p = picks.pop(0)
        cat = p["category"]
        has_rules = bool(categories()[cat]["rules"])
        v = variants(cat, per_cat, c["intraday_per_category"] if has_rules else 0, entries, lap, sigs, names,
                     top + 1 + len(new), sid, rng, prio)
        if not v:
            # no templates left to vary (e.g. its best ideas were archived): give the slot to the next category
            skip.add(cat)
            chosen = {q["category"] for q in kept + picks}
            more = [q for q in pick(entries, lap, history=history, exclude=skip) if q["category"] not in chosen]
            if more and len(kept) + len(picks) < c["categories"]:
                picks.append({**more[0], "why": more[0]["why"] + f"; replaces {cat}, which had nothing left to vary"})
            continue
        counts[cat] = {"daily": sum(not e.get("timeframe") for e in v), "intraday": sum(bool(e.get("timeframe")) for e in v)}
        new += v
        kept.append(p)
    picks = kept
    nc = None
    if new_category:
        size = new_n or int(min(c["new_category_max"], max(c["new_category_min"], c["new_category_share"] * daily_rate * 1.2)))
        hold = (start + timedelta(minutes=60)).strftime(FMT)
        until = (start + timedelta(minutes=120)).strftime(FMT)
        v = new_category_ideas(new_category, size, sigs, names, top + 1 + len(new), sid, rng,
                               {"priority": prio, "hold_until": hold, "share": c["new_category_share"],
                                "share_until": until})
        new += v
        nc = {"category": new_category, "queued": len(v), "hold_until": hold, "share_until": until,
              "share": c["new_category_share"]}
    rec = {"id": sid, "started": start.strftime(FMT), "categories": [p["category"] for p in picks],
           "why": {p["category"]: p["why"] for p in picks}, "queued": counts, "new_category": nc,
           "throughput_per_hour": round(hourly), "laptop_active": tp["laptop_active"], "total_queued": len(new)}
    if save:
        backlog.save(entries + new)
        DIR.mkdir(parents=True, exist_ok=True)
        with LOG.open("a") as fh:
            fh.write(json.dumps(rec) + "\n")
    rec["ideas"] = new
    return rec


# ------------------------------------------------------------------ reporting
def _archived(prefix: str) -> list[dict]:
    try:
        from . import archive
    except ImportError:
        return []
    files = {r[3] for r in archive.index_rows() if len(r) > 3 and r[1].startswith(prefix)}
    out = []
    for f in sorted(files):
        with gzip.open(archive.ARCHIVE_DIR / f, "rt", encoding="utf-8") as fh:
            for line in fh:
                d = json.loads(line)
                if d["name"].startswith(prefix):
                    out.append(d["entry"])
    return out


def results(sid: int, entries: list[dict] | None = None, lap: list[dict] | None = None) -> dict[str, dict]:
    """name -> {category, status, result, tested_on, tested_at} for every idea the sprint queued."""
    prefix = f"sp{sid}_"
    entries = backlog.load() if entries is None else entries
    lap = laptop_records() if lap is None else lap
    out = {}
    for e in _archived(prefix) + [e for e in entries if e["name"].startswith(prefix)]:
        out[e["name"]] = {"category": e.get("sprint_category"), "status": e.get("status"), "result": e.get("result"),
                          "tested_on": e.get("tested_on", "actions" if e.get("result") else None),
                          "timeframe": e.get("timeframe")}
    for r in lap:
        if r["name"].startswith(prefix) and not r.get("error") and r["name"] in out:
            o = out[r["name"]]
            if not o["result"] or o["tested_on"] == "laptop":
                o.update(result=r["result"], tested_on="laptop", laptop_passed=r["passed"])
            o["laptop_passed"] = r["passed"]
    return out


def _passed(o: dict) -> bool:
    return bool(o.get("laptop_passed")) or o.get("status") in ("forward testing", "approved", "passed tests, waiting for a slot")


def share_check(rec: dict, lap: list[dict], res: dict[str, dict]) -> dict | None:
    """How big a share of the laptop's tests in the new category's hour came from it."""
    nc = rec.get("new_category")
    if not nc:
        return None
    lo, hi = nc["hold_until"], nc["share_until"]
    window = [r for r in lap if lo <= (r.get("result") or {}).get("tested_at", "") < hi]
    mine = [r for r in window if (res.get(r["name"]) or {}).get("category") == nc["category"]]
    return {"window_tests": len(window), "new_category_tests": len(mine),
            "share": round(len(mine) / len(window), 3) if window else None}


def report(sid: int | None = None, write: bool = True) -> str:
    history = load_log()
    if not history:
        return "No sprint has run yet."
    rec = next((s for s in history if s["id"] == sid), None) if sid else history[-1]
    if rec is None:
        return f"No sprint {sid}."
    lap = laptop_records(since=datetime.strptime(rec["started"], FMT).replace(tzinfo=timezone.utc))
    res = results(rec["id"], lap=lap)
    cats = rec["categories"] + ([rec["new_category"]["category"]] if rec.get("new_category") else [])
    lines = [f"# Sprint {rec['id']} report", "",
             f"Started {rec['started']} UTC. Throughput then: ~{rec['throughput_per_hour']:,} tests/hour "
             f"(MacBook tester {'on' if rec['laptop_active'] else 'OFF'}).", "",
             "| Category | Queued | Tested | Passed | Best (Sharpe / vs SPY per year / max DD) |",
             "|---|---|---|---|---|"]
    tot = {"q": 0, "t": 0, "p": 0}
    for cat in cats:
        rows = [o for o in res.values() if o["category"] == cat]
        done = [o for o in rows if (o.get("result") or {}).get("sharpe") is not None]
        best = max(done, key=lambda o: score(o["result"]), default=None)
        n_pass = sum(_passed(o) for o in rows)
        tot["q"] += len(rows)
        tot["t"] += len(done)
        tot["p"] += n_pass
        b = "-"
        if best:
            r = best["result"]
            x = r.get("excess_cagr")
            b = (f"{r.get('sharpe')} / {x * 100:+.1f}% / {abs(r.get('max_drawdown') or 0) * 100:.0f}%"
                 if x is not None else f"{r.get('sharpe')} / n/a / {abs(r.get('max_drawdown') or 0) * 100:.0f}%")
        label = cat + (" (new)" if rec.get("new_category") and cat == rec["new_category"]["category"] else "")
        lines.append(f"| {label} | {len(rows)} | {len(done)} | {n_pass} | {b} |")
    lines += ["", f"Total: {tot['q']} queued, {tot['t']} tested, {tot['p']} passed every test.", ""]
    for cat, why in rec.get("why", {}).items():
        lines.append(f"- {cat}: picked for {why}.")
    passes = sorted((n for n, o in res.items() if _passed(o)), key=lambda n: -score(res[n]["result"] or {}))
    if passes:
        lines += ["", "Passes (re-tested in Actions before any forward test): " + ", ".join(passes[:10])]
    sc = share_check(rec, lap, res)
    if sc:
        pct = f"{sc['share'] * 100:.0f}%" if sc["share"] is not None else "n/a (no laptop tests in that hour yet)"
        lines += ["", f"New category hour ({rec['new_category']['hold_until']} to {rec['new_category']['share_until']}): "
                      f"{sc['new_category_tests']} of {sc['window_tests']} laptop tests = {pct} (target "
                      f"{rec['new_category']['share'] * 100:.0f}%)."]
    waiting = sum(1 for o in res.values() if o.get("timeframe") and not (o.get("result") or {}).get("sharpe"))
    if waiting:
        lines.append(f"{waiting} hourly/minute ideas are still waiting for an Actions run.")
    text = "\n".join(lines) + "\n"
    if write:
        REPORTS.mkdir(parents=True, exist_ok=True)
        (REPORTS / f"sprint_{rec['id']:04d}.md").write_text(text)
    return text


def run(new_category: str | None, seed: int | None = None) -> dict:
    """What the scheduled session calls: report the last sprint, then start the next one."""
    prev = report() if load_log() else None
    rec = plan(new_category, seed=seed)
    rec.pop("ideas", None)
    return {"previous_report": prev, "sprint": rec}


def fmt_plan(rec: dict) -> str:
    lines = [f"Sprint {rec['id']} queued {rec['total_queued']:,} new ideas (throughput ~{rec['throughput_per_hour']:,}/hour)."]
    for cat in rec["categories"]:
        q = rec["queued"].get(cat, {})
        lines.append(f"- {cat}: {q.get('daily', 0)} daily + {q.get('intraday', 0)} intraday ({rec['why'][cat]})")
    nc = rec.get("new_category")
    if nc:
        lines.append(f"- NEW {nc['category']}: {nc['queued']} ideas, {nc['share'] * 100:.0f}% of every batch "
                     f"from {nc['hold_until']} to {nc['share_until']} UTC")
    return "\n".join(lines)


def held(e: dict, now: str) -> bool:
    return bool(e.get("hold_until")) and e["hold_until"] > now


def sharing(e: dict, now: str) -> bool:
    return bool(e.get("share")) and e.get("share_until", "") > now and not held(e, now)


def split_shared(ideas: list[dict], n: int, now: str | None = None) -> tuple[list[dict], list[dict]]:
    """Ideas in their share hour get round(share * n) of a batch of n; held ideas get nothing yet."""
    now = now or now_utc().strftime(FMT)
    ready = [e for e in ideas if not held(e, now)]
    shared = [e for e in ready if sharing(e, now)]
    others = [e for e in ready if not sharing(e, now)]
    k = min(len(shared), int(math.floor(n * max([e["share"] for e in shared] + [0]) + 0.5)))
    return shared[:k], others
