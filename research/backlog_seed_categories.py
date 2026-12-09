"""Adds Jaylen's 50 strategy categories (2026-12-09) to research/backlog.jsonl.

Each category was researched and turned into mechanical rules in autotrader/price_action.py (daily families,
also reused on intraday bars as "pa_<name>") and autotrader/intraday_rules_extra.py (session rules). This
script queues them on liquid ETFs with the source's settings plus a few nearby settings. Categories the
existing rules already cover get a handful of new variants instead of duplicates, and categories that
cannot be tested honestly here (HFT, market making, DCA) are documented in research/categories_50.md.

Re-running only appends names that are not in the backlog yet; statuses written by the pipeline are kept.

    python research/backlog_seed_categories.py
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "backlog.jsonl"
sys.path.insert(0, str(ROOT))
from autotrader.families import FAMILIES  # noqa: E402
from autotrader.intraday_rules import INFO as IINFO, RULES  # noqa: E402
from autotrader.price_action_sources import SOURCES  # noqa: E402
from autotrader.universes import LEVERAGE, U  # noqa: E402

WHY = {
    "pa": "orders cluster at visible highs, lows and zones (stops, limit orders, breakout entries), so price tends to react there",
    "smc": "large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned",
    "ind": "investors under-react and then herd, so trend and momentum readings of an indicator persist for a while",
    "quant": "prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital",
    "news": "investors demand a premium for holding stocks over scheduled macro announcements, when risk is resolved",
    "session": "the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist",
}
KIND = {"sr_bounce": "pa", "breakout_volume": "pa", "breakout_retest": "pa", "trendline": "pa", "demand_zone": "pa",
        "market_structure": "smc", "fvg_retrace": "smc", "order_block": "smc", "structure_block": "smc",
        "liquidity_sweep": "smc", "candle_pattern": "pa", "macd_cross": "ind", "rsi_divergence": "ind", "ema_cross": "ind",
        "ema_trend": "ind", "adx_trend": "ind", "ichimoku": "ind", "supertrend": "ind", "displacement": "smc",
        "premium_discount": "smc", "regression_channel": "quant", "bb_squeeze": "quant", "grid_ladder": "quant",
        "stat_arb_residual": "quant", "pairs_ols": "quant", "macro_announcement": "news"}

entries: list[dict] = []


def tag_of(params: dict) -> str:
    if not params:
        return "base"
    return "_".join(str(v).lower().replace("-", "m").replace(".", "p") if not isinstance(v, bool)
                    else (k if v else "no" + k) for k, v in params.items())


def dadd(fam, symbols, params=None, prio=1, trade=None, label=None):
    """Daily idea."""
    params = dict(params or {})
    desc, src, url = SOURCES[fam]
    syms = list(dict.fromkeys(symbols))
    traded = list(dict.fromkeys(trade)) if trade else syms
    lab = label or "_".join(s.lower() for s in syms)
    e = {"name": f"pa_{fam}_{lab}_{tag_of(params)}".lower(), "family": fam, "core_idea": fam, "symbols": syms,
         **({"trade_symbols": traded} if trade else {}), "params": params, "overlays": [],
         "summary": f"{desc}. On {', '.join(syms)} (daily), settings {params or 'as published'}.",
         "why": WHY[KIND[fam]], "source": src, "url": url, "priority": prio, "category_list": "jaylen_50"}
    lev = max([LEVERAGE.get(x, 1) for x in traded] + [1])
    if lev > 1:
        e["leverage"] = lev
    entries.append(e)


def iadd(rule, sym, tf, params=None, prio=2):
    """Intraday idea (flat at the close)."""
    params = dict(params or {})
    desc, src, url = IINFO[rule]
    e = {"name": f"gi_{rule}_{sym.lower()}_{tf}_{tag_of(params)}".lower(), "family": "intraday_" + rule,
         "core_idea": "intraday_" + rule, "rule": rule, "symbols": [sym], "timeframe": tf, "flat_overnight": True,
         "params": params, "overlays": [], "summary": f"{desc} {sym} on {tf} bars, settings {params or 'as published'}.",
         "why": WHY["session"] if not rule.startswith("pa_") else WHY[KIND[rule[3:]]], "source": src, "url": url,
         "priority": prio, "category_list": "jaylen_50"}
    if LEVERAGE.get(sym, 1) > 1:
        e["leverage"] = LEVERAGE[sym]
    entries.append(e)


# ---------------------------------------------------------------- daily
CORE = ["SPY", "QQQ", "IWM", "SMH", "XLK"]
LEV = ["TQQQ", "UPRO"]          # 3x: only way a low-exposure rule can out-earn SPY buy-and-hold
DAILY = {   # family: list of param sets (first = the source's own settings)
    "sr_bounce": [{}, {"n": 50}, {"n": 20, "trend": 200}],
    "breakout_volume": [{}, {"n": 55, "atr_mult": 4.0}, {"n": 20, "vol_mult": 1.2}],
    "breakout_retest": [{}, {"n": 55, "within": 15}, {"n": 20, "rr": 3.0}],
    "trendline": [{}, {"mode": "bounce"}, {"k": 3}],
    "demand_zone": [{}, {"disp": 1.2, "base": 0.8}, {"rr": 3.0, "max_hold": 30}],
    "market_structure": [{}, {"mode": "bos"}, {"mode": "any", "k": 5}],
    "fvg_retrace": [{}, {"trend": 200}, {"min_gap": 0.3, "rr": 3.0}],
    "order_block": [{}, {"require_fvg": True}, {"n": 50, "disp": 0.8}],
    "structure_block": [{}, {"kind": "mitigation"}, {"require_fvg": True}],
    "liquidity_sweep": [{}, {"confirm": True}, {"n": 10, "trend": 200}],
    "candle_pattern": [{}, {"pattern": "hammer"}, {"pattern": "inside_break"}, {"pattern": "morning_star"}],
    "macd_cross": [{}, {"zero_filter": True}],
    "rsi_divergence": [{}, {"k": 5, "lookback": 60}],
    "ema_cross": [{}, {"fast": 20, "slow": 50}, {"fast": 50, "slow": 200}],
    "ema_trend": [{}, {"slope": 20}, {"n": 100}],
    "adx_trend": [{}, {"thr": 20}],
    "ichimoku": [{}],
    "supertrend": [{}, {"n": 10, "mult": 2.0}, {"n": 20, "mult": 4.0}],
    "displacement": [{}, {"k": 2.0, "hold": 10}],
    "premium_discount": [{}, {"n": 100, "entry": 0.25}],
    "regression_channel": [{}, {"n": 100, "k": 2.0}, {"n": 20, "k": 1.5, "max_hold": 10}],
    "bb_squeeze": [{}, {"pct": 0.1, "window": 252}],
    "grid_ladder": [{}, {"step": 0.03, "levels": 4, "trend": 200}, {"n": 50, "step": 0.015, "levels": 6}],
}
LEV_FAMS = {"sr_bounce", "liquidity_sweep", "fvg_retrace", "order_block", "structure_block", "demand_zone",
            "rsi_divergence", "regression_channel", "grid_ladder", "premium_discount", "supertrend", "ema_trend",
            "market_structure", "ichimoku", "adx_trend", "bb_squeeze"}
for fam, sets in DAILY.items():
    for i, p in enumerate(sets):
        for sym in CORE:
            dadd(fam, [sym], p, prio=1 if i == 0 else 2)
    dadd(fam, U["growth"], sets[0], prio=2, label="growth")
    if fam in LEV_FAMS:
        for sym in LEV:
            dadd(fam, [sym], sets[0], prio=2)
# shorting versions of the symmetric rules on the broad index only (equity shorts usually cost money)
for fam in ("market_structure", "supertrend", "macd_cross", "fvg_retrace", "liquidity_sweep", "order_block"):
    dadd(fam, ["SPY"], {"short": True}, prio=3)
    dadd(fam, ["QQQ"], {"short": True}, prio=3)

# statistical arbitrage (Avellaneda-Lee) on sector and industry ETFs against SPY
for uni in ("sectors", "sectors_plus", "industries"):
    for p in ({}, {"hedge": False}, {"short": True}, {"n": 30, "entry": 1.5}):
        dadd("stat_arb_residual", U[uni] + ["SPY"], {"market": "SPY", **p}, prio=1 if not p else 2, label=uni)
# pairs with a rolling hedge ratio (complements the older log-ratio pairs_reversion family)
PAIRS = [("XLK", "QQQ"), ("SMH", "XLK"), ("SPY", "DIA"), ("IWM", "SPY"), ("XLY", "XLP"), ("XLF", "KRE"),
         ("GLD", "GDX"), ("EFA", "EEM"), ("XLE", "XOP"), ("IEF", "TLT")]
for a, b in PAIRS:
    dadd("pairs_ols", [a, b], {"a": a, "b": b}, prio=1, label=f"{a}_{b}")
    dadd("pairs_ols", [a, b], {"a": a, "b": b, "long_only": True}, prio=2, label=f"{a}_{b}")
    dadd("pairs_ols", [a, b], {"a": a, "b": b, "n": 120, "entry": 1.5}, prio=2, label=f"{a}_{b}")
# news-based: scheduled macro announcements
for sym in ("SPY", "QQQ", "UPRO", "TQQQ"):
    for p in ({}, {"events": ["fomc"]}, {"events": ["nfp"]}, {"pre": 1}):
        dadd("macro_announcement", [sym], p, prio=1 if not p else 2)

# ---------------------------------------------------------------- intraday
ISYM = ["SPY", "QQQ", "IWM"]
SESSION = {
    "silver_bullet": ([{}, {"sweep": "prev_day"}, {"rr": 1.5}, {"window_start": 840, "window_end": 900}], ("1m", "5m")),
    "judas_swing": ([{}, {"window": 60, "min_move": 0.003}], ("5m", "15m")),
    "power_of_three": ([{}, {"range_minutes": 30}, {"rr": 1.0}], ("5m", "15m", "30m")),
    "pdhl": ([{}, {"mode": "sweep"}], ("5m", "15m", "30m")),
    "vol_breakout": ([{}, {"k": 0.3}, {"k": 0.7}], ("5m", "15m", "30m")),
    "vwap_bands": ([{}, {"mode": "break", "k": 1.0}, {"k": 2.5, "skip_first_bars": 6}], ("1m", "5m", "15m")),
    "value_area": ([{}, {"kind": "volume"}, {"mode": "acceptance"}, {"kind": "volume", "mode": "acceptance"}],
                   ("15m", "30m")),
}
for rule, (sets, tfs) in SESSION.items():
    for i, p in enumerate(sets):
        for sym in ISYM:
            for tf in tfs:
                iadd(rule, sym, tf, p, prio=2 if i == 0 else 3)
    iadd(rule, "TQQQ", tfs[-1], sets[0], prio=3)

PA_TF = ("5m", "15m", "1h")
for fam in DAILY:
    for sym in ("SPY", "QQQ"):
        for tf in PA_TF:
            p = {"short": True} if fam != "grid_ladder" else {"step": {"5m": 0.002, "15m": 0.003, "1h": 0.005}[tf]}
            iadd("pa_" + fam, sym, tf, p, prio=2 if tf == "15m" else 3)


def main():
    existing = {}
    if OUT.exists():
        for line in OUT.read_text().splitlines():
            if line.strip():
                e = json.loads(line)
                existing[e["name"]] = e
    taken = {p.stem for p in (ROOT / "strategies").glob("*/*.py")}
    for e in entries:
        assert e["family"] in FAMILIES or (e.get("rule") in RULES), e["name"]
    next_id = max([x.get("id", 0) for x in existing.values()] + [0]) + 1
    added = []
    seen = set()
    with OUT.open("a") as fh:
        for e in entries:
            if e["name"] in existing or e["name"] in taken or e["name"] in seen:
                continue
            seen.add(e["name"])
            row = {"id": next_id, "added": date.today().isoformat(), **e, "status": "queued"}
            fh.write(json.dumps(row) + "\n")
            next_id += 1
            added.append(e["name"])
    daily = sum(1 for e in entries if not e.get("timeframe"))
    print(f"generated {len(entries)} ({daily} daily, {len(entries) - daily} intraday); added {len(added)}; "
          f"backlog size {len(existing) + len(added)}")


if __name__ == "__main__":
    main()
