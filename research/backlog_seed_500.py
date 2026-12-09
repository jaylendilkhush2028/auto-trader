"""Adds categories 51-500 of Jaylen's strategy list (2026-12-09) to research/backlog.jsonl.

Rules live in autotrader/indicator_rules.py, pattern_rules.py, flow_rules.py, stat_rules.py and
intraday_rules_extra.py; research/categories_500.md maps every category to its rule (or says why it can't be
tested here). Entries carry category_list "jaylen_500". Re-running only appends names not in the backlog yet.

    python research/backlog_seed_500.py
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
from autotrader.pattern_rules import PATTERNS  # noqa: E402
from autotrader.price_action_sources import SOURCES  # noqa: E402
from autotrader.stat_rules import ML_MODELS  # noqa: E402
from autotrader.universes import LEVERAGE, U  # noqa: E402

D = "https://doi.org/"
MORE = {   # sources for families without an entry in price_action_sources
    "chart_pattern": ("[51-80 Chart patterns] Head & shoulders, double/triple tops & bottoms, rectangles, triangles, wedges, broadening, diamonds, cup & handle from confirmed swing points",
                      "Lo, Mamaysky & Wang, 'Foundations of Technical Analysis' (J. Finance 2000); Bulkowski, 'Encyclopedia of Chart Patterns' (2005)",
                      D + "10.1111/0022-1082.00265"),
    "flag_pattern": ("[72-73 Flags / pennants] Pole of 4+ ATR, shallow consolidation, break of its high", "Bulkowski (2005); Edwards & Magee", ""),
    "rounding": ("[77-78 Rounding bottom / top] Quadratic fit with a centred vertex, break of the rim", "Edwards & Magee, 'Technical Analysis of Stock Trends'", ""),
    "fib_rule": ("[51-53, 219 Fibonacci retracement / extension / Elliott wave 3 / ICT OTE]",
                 "Boroden, 'Fibonacci Trading' (2008); Frost & Prechter, 'Elliott Wave Principle' (1978)", ""),
    "harmonic": ("[54-60 Harmonic patterns] Gartley, bat, butterfly, crab, cypher, AB=CD traded in the potential reversal zone",
                 "Carney, 'Harmonic Trading' vol. 1-2 (2010); Gartley, 'Profits in the Stock Market' (1935)", ""),
    "bar_breakout": ("[161-200 Bar breakouts] Previous day/week/month high-low, inside/outside day, NR4, three-bar, turtle soup, failed breakout, VCP, compression",
                     "Crabel (1990); Raschke & Connors, 'Street Smarts' (1995: turtle soup); Minervini (2013: VCP); Williams (1999)", ""),
    "vsa_signal": ("[251, 260-270 VSA] Climaxes, stopping volume, no supply/demand, absorption, effort vs result, exhaustion, volume divergence",
                   "Williams, 'Master the Markets' (1993); Wyckoff method", ""),
    "wyckoff": ("[252-259 Wyckoff] Spring, upthrust, sign of strength/weakness, last point of support/supply in trading ranges",
                "Pruden, 'The Three Skills of Top Trading' (2007); Wyckoff course (1931)", ""),
    "ict_zone": ("[206, 207, 211, 212, 242-244 ICT zones] Inversion FVG, balanced price range, rejection block, propulsion block; mid = consequent encroachment / mean threshold",
                 "ICT mentorship concepts; LuxAlgo concept library", "https://www.luxalgo.com/library/concept/unicorn/"),
    "liquidity_pool": ("[214-216, 233-238 Liquidity pools] Equal highs/lows: sweep-and-reclaim (raid, inducement) or run-through",
                       "ICT; Osler (J. Finance 2003) stop-loss clustering", D + "10.1111/1540-6261.00594"),
    "ict_2022": ("[220, 225-227, 249-250 ICT 2022 model / market maker model] Liquidity sweep, market structure shift, FVG entry",
                 "ICT 2022 mentorship (public YouTube series)", ""),
    "smt_divergence": ("[230-232 SMT / intermarket divergence] One index makes a new low, its partner doesn't",
                       "ICT SMT; Murphy, 'Intermarket Analysis' (2004)", ""),
    "weekly_profile": ("[228 ICT weekly profile] Buy a down Tuesday in a weekly uptrend, hold to Friday", "ICT weekly profiles", ""),
    "volume_profile": ("[282-296 Composite / fixed-range volume profile] VAL bounce, POC reclaim, VAH acceptance, LVN break",
                       "Steidlmayer; Dalton, 'Markets in Profile' (2007)", ""),
    "vrp_switch": ("[377-380 Volatility risk premium] Risk-on while VIX exceeds realized volatility",
                   "Bollerslev, Tauchen & Zhou, 'Expected Stock Returns and Variance Risk Premia' (RFS 2009)", D + "10.1093/rfs/hhp008"),
    "ou_reversion": ("[304 Ornstein-Uhlenbeck] Rolling AR(1) fit, half-life filter, s-score entries",
                     "Avellaneda & Lee (2010); Chan, 'Algorithmic Trading' (2013)", D + "10.1080/14697680903124632"),
    "kalman_trend": ("[305 Kalman filter trend] Local linear trend filter, long while the slope is positive", "Harvey, 'Forecasting, Structural Time Series Models and the Kalman Filter' (1989)", ""),
    "kalman_pairs": ("[301, 305 Kalman pairs] Dynamic hedge ratio, forecast-error z-score", "Chan, 'Algorithmic Trading' (2013), ch. 3", ""),
    "markov_chain": ("[309 Markov chain] Up/down-day state transitions estimated on a rolling window", "Neftci, 'Naive trading rules in financial markets and Wiener-Kolmogorov prediction theory' (J. Business 1991)", ""),
    "bayes_updown": ("[307 Bayesian] Beta posterior of the up-day rate", "Gelman et al., 'Bayesian Data Analysis'; hit-rate momentum", ""),
    "hmm_regime": ("[306 Hidden Markov model] 2-state Gaussian HMM, walk-forward refits, filtered regime probability",
                   "Hamilton (Econometrica 1989); Ang & Bekaert (RFS 2002); Nystrup et al. (2017)", D + "10.2307/1912559"),
    "q_learning": ("[331-334 Reinforcement learning] Tabular Q-learning over 8 market states", "Watkins & Dayan, 'Q-learning' (Machine Learning 1992); Moody & Saffell (2001)", D + "10.1007/BF00992698"),
    "wf_model": ("[310-329, 340 Machine learning] Walk-forward scikit-learn classifiers on 12 price/volume features",
                 "Gu, Kelly & Xiu, 'Empirical Asset Pricing via Machine Learning' (RFS 2020); Krauss, Do & Huck (EJOR 2017)", D + "10.1093/rfs/hhaa009"),
    "ratio_regime": ("[357-360 Yield curve / credit spread] Risk-on while the bond-ETF ratio is above its average",
                     "Estrella & Mishkin (1998) yield curve; Gilchrist & Zakrajsek (AER 2012) credit spreads", D + "10.1257/aer.102.4.1692"),
    "pairs_ols": SOURCES["pairs_ols"],
}
WHY = {
    "ind": "investors under-react and then herd, so indicator readings of trend or exhaustion persist for a while",
    "pattern": "chart patterns mark where many traders place orders and stops, so breaks of those levels can run",
    "flow": "unusual volume against the price move shows large players absorbing supply or demand",
    "smc": "large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves show their positioning",
    "stat": "a model fitted only to the past may find persistent structure that simple rules miss",
    "macro": "bond, credit and volatility markets price risk before stocks do",
    "session": "the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist",
    "exit": "how a position is sized and exited can matter as much as the entry signal",
}
KIND = {f: "ind" for f in ("ma_rule", "osc_rule", "rsi_failure_swing", "rsi_range_shift", "elder_ray", "parabolic_sar",
                           "bollinger_rule", "keltner_reversion", "atr_rule")}
KIND.update({f: "pattern" for f in ("chart_pattern", "flag_pattern", "rounding", "fib_rule", "harmonic", "bar_breakout")})
KIND.update({f: "flow" for f in ("vsa_signal", "wyckoff", "volume_profile")})
KIND.update({f: "smc" for f in ("ict_zone", "liquidity_pool", "ict_2022", "smt_divergence", "weekly_profile")})
KIND.update({f: "stat" for f in ("ou_reversion", "kalman_trend", "kalman_pairs", "markov_chain", "bayes_updown",
                                 "hmm_regime", "q_learning", "wf_model", "pairs_ols")})
KIND.update({"vrp_switch": "macro", "ratio_regime": "macro"})

entries: list[dict] = []
_names: set[str] = set()


def src(fam):
    return MORE.get(fam) or SOURCES.get(fam) or (fam, "see the rule's docstring", "")


def tag_of(params: dict) -> str:
    if not params:
        return "base"
    parts = []
    for k, v in params.items():
        if isinstance(v, bool):
            parts.append(k if v else "no" + k)
        elif isinstance(v, (list, tuple)):
            parts.append("-".join(str(x) for x in v))
        else:
            parts.append(str(v))
    return "_".join(parts).lower().replace(".", "p").replace("-", "m").replace("^", "")


def dadd(fam, symbols, params=None, prio=2, trade=None, label=None, overlays=(), name=None, kind=None):
    params = dict(params or {})
    desc, s_, url = src(fam)
    syms = list(dict.fromkeys(symbols))
    traded = list(dict.fromkeys(trade)) if trade else syms
    lab = label or "_".join(x.lower().replace("^", "") for x in syms)
    ov = list(overlays)
    ovtag = "".join("_" + (o if isinstance(o, str) else o[0]) for o in ov)
    e = {"name": name or f"c5_{fam}_{lab}_{tag_of(params)}{ovtag}".lower(), "family": fam, "core_idea": fam,
         "symbols": syms, **({"trade_symbols": traded} if trade else {}), "params": params, "overlays": ov,
         "summary": f"{desc}. On {', '.join(syms)} (daily), settings {params or 'as published'}"
                    + (f", overlays {ov}" if ov else "") + ".",
         "why": WHY[kind or KIND.get(fam, "ind")], "source": s_, "url": url, "priority": prio,
         "category_list": "jaylen_500"}
    if e["name"] in _names:
        return
    _names.add(e["name"])
    lev = max([LEVERAGE.get(x, 1) for x in traded] + [1])
    if lev > 1:
        e["leverage"] = lev
    entries.append(e)


def iadd(rule, sym, tf, params=None, prio=2):
    params = dict(params or {})
    desc, s_, url = IINFO[rule]
    base = rule[3:] if rule.startswith("pa_") else None
    e = {"name": f"gi_{rule}_{sym.lower()}_{tf}_{tag_of(params)}".lower(), "family": "intraday_" + rule,
         "core_idea": "intraday_" + rule, "rule": rule, "symbols": [sym], "timeframe": tf, "flat_overnight": True,
         "params": params, "overlays": [], "summary": f"{desc} {sym} on {tf} bars, settings {params or 'as published'}.",
         "why": WHY[KIND.get(base, "session")] if base else WHY["session"], "source": s_, "url": url,
         "priority": prio, "category_list": "jaylen_500"}
    if LEVERAGE.get(sym, 1) > 1:
        e["leverage"] = LEVERAGE[sym]
    entries.append(e)


C5 = ["SPY", "QQQ", "IWM", "SMH", "XLK"]
C3 = ["SPY", "QQQ", "SMH"]

# ---------------------------------------------------------------- 81-150 indicators
LEVEL = {"rsi", "cci", "stoch", "slow_stoch", "dss", "williams", "mfi", "roc", "mom", "tsi", "cmf", "trix", "aroon",
         "force", "eom", "macd_hist", "macd", "ppo"}
for ind in ("rsi", "cci", "stoch", "slow_stoch", "dss", "williams", "mfi", "roc", "mom", "tsi", "cmf", "trix", "aroon",
            "force", "eom", "macd_hist", "macd", "ppo", "obv", "ad", "vol_osc", "di"):
    modes = ["zero", "signal", "divergence", "hidden_divergence"] + (["level"] if ind in LEVEL else [])
    for mode in modes:
        p = {"ind": ind, "mode": mode}
        if mode == "level":
            p["trend"] = 200              # oversold buys only in an uptrend (Connors-style)
        for sym in C3:
            dadd("osc_rule", [sym], p, prio=2)
    dadd("osc_rule", ["TQQQ"], {"ind": ind, "mode": "signal"}, prio=3)
MA_KINDS = ("sma", "ema", "wma", "hma", "dema", "tema", "zlema", "kama")
MA_MODES = {"trend": {"n": 50}, "cross": {"fast": 20, "slow": 50}, "triple": {"fast": 10, "slow": 50},
            "ribbon": {"fast": 10, "slow": 60}, "envelope": {"n": 20, "pct": 0.03}, "pullback": {"fast": 20, "slow": 50},
            "bounce": {"n": 50}, "reversal": {"n": 50, "k": 5}, "slope": {"n": 50, "k": 5}, "mtf": {"fast": 10, "n": 30, "slow": 150}}
for kind in MA_KINDS:
    for mode, p in MA_MODES.items():
        for sym in ("SPY", "QQQ"):
            dadd("ma_rule", [sym], {"kind": kind, "mode": mode, **p}, prio=2)
NAMED_MA = [  # categories 111-118 with their usual settings
    {"kind": "sma", "mode": "cross", "fast": 50, "slow": 200},                    # golden cross
    {"kind": "sma", "mode": "cross", "fast": 50, "slow": 200, "side": "both"},    # golden + death cross
    {"kind": "ema", "mode": "pullback", "fast": 20, "slow": 100},                 # 20 EMA pullback
    {"kind": "ema", "mode": "trend", "n": 50}, {"kind": "ema", "mode": "trend", "n": 100},
    {"kind": "sma", "mode": "trend", "n": 200}, {"kind": "ema", "mode": "bounce", "n": 200, "tol": 0.01},
    {"kind": "ema", "mode": "envelope", "n": 20, "pct": -0.02},                    # envelope breakout
]
for p in NAMED_MA:
    for sym in C5:
        dadd("ma_rule", [sym], p, prio=2)
    dadd("ma_rule", ["TQQQ"], p, prio=3)
    dadd("ma_rule", ["UPRO"], p, prio=3)
for fam, sets in {"rsi_failure_swing": [{}], "rsi_range_shift": [{}], "elder_ray": [{}],
                  "parabolic_sar": [{}, {"af": 0.01, "amax": 0.1}], "keltner_reversion": [{}, {"trend": 200}],
                  "bollinger_rule": [{"mode": "walk"}, {"mode": "width"}, {"mode": "reentry"}],
                  "atr_rule": [{"mode": "breakout"}, {"mode": "stop", "n": 22, "k": 3.0}]}.items():
    for p in sets:
        for sym in C5:
            dadd(fam, [sym], p, prio=2)
        dadd(fam, ["TQQQ"], p, prio=3)

# ---------------------------------------------------------------- 51-80 patterns, 161-200 breakouts
PAT_MARKETS = [(["SPY"], None), (["QQQ"], None), (["IWM"], None), (U["sectors"], "sectors"), (U["growth"], "growth")]
for pat in PATTERNS:
    bear = pat in ("head_shoulders", "double_top", "triple_top", "rising_wedge", "desc_triangle", "diamond_top",
                   "inverse_cup_handle")
    for syms, lab in PAT_MARKETS:
        dadd("chart_pattern", syms, {"pattern": pat, **({"short": True} if bear else {})}, prio=2, label=lab)
for fam, sets in {"flag_pattern": [{}, {"kind": "pennant"}], "rounding": [{}],
                  "fib_rule": [{"mode": "retrace"}, {"mode": "extension"}, {"mode": "ote", "lo": 0.62, "hi": 0.79},
                               {"mode": "elliott", "lo": 0.382, "hi": 0.786}],
                  "harmonic": [{"pattern": p} for p in ("gartley", "bat", "butterfly", "crab", "cypher", "abcd")],
                  "bar_breakout": [{"kind": k} for k in ("prev_day", "prev_week", "prev_month", "inside_day", "outside_day",
                                                         "nr4", "three_bar", "turtle_soup", "failed_breakout", "vcp",
                                                         "compression")]}.items():
    for p in sets:
        for syms, lab in PAT_MARKETS:
            dadd(fam, syms, p, prio=2, label=lab)
    for p in sets[:2]:
        dadd(fam, ["TQQQ"], p, prio=3)

# ---------------------------------------------------------------- 201-300 smart money, Wyckoff/VSA, profile
for sig in ("selling_climax", "stopping_volume", "no_supply", "absorption", "exhaustion", "volume_divergence"):
    for sym in C5:
        dadd("vsa_signal", [sym], {"signal": sig}, prio=2)
for sig in ("buying_climax", "no_demand"):
    for sym in ("SPY", "QQQ"):
        dadd("vsa_signal", [sym], {"signal": sig, "short": True}, prio=3)
for ev in ("spring", "sos", "lps"):
    for sym in C5:
        dadd("wyckoff", [sym], {"event": ev}, prio=2)
for ev in ("upthrust", "sow", "lpsy"):
    for sym in ("SPY", "QQQ"):
        dadd("wyckoff", [sym], {"event": ev}, prio=3)
for model in ("ifvg", "bpr", "rejection", "propulsion"):
    for entry in ("edge", "mid"):
        for sym in C3:
            dadd("ict_zone", [sym], {"model": model, "entry": entry}, prio=2)
for mode in ("sweep", "run"):
    for sym in C5:
        dadd("liquidity_pool", [sym], {"mode": mode}, prio=2)
for sym in C5:
    dadd("ict_2022", [sym], {}, prio=2)
    dadd("weekly_profile", [sym], {}, prio=2)
for a, b in (("SPY", "QQQ"), ("QQQ", "SPY"), ("SPY", "IWM"), ("IWM", "SPY"), ("SPY", "DIA"), ("XLK", "SMH"), ("QQQ", "SMH")):
    dadd("smt_divergence", [a, b], {"a": a, "b": b}, prio=2, trade=[a], label=f"{a}_{b}")
for mode in ("val_bounce", "poc_reclaim", "vah_break", "lvn_break"):
    for sym in C3:
        dadd("volume_profile", [sym], {"mode": mode}, prio=2)

# ---------------------------------------------------------------- 301-340 stats / ML / RL
for sym in C5:
    dadd("ou_reversion", [sym], {}, prio=2)
    dadd("kalman_trend", [sym], {}, prio=2)
    dadd("markov_chain", [sym], {}, prio=2)
    dadd("markov_chain", [sym], {"k": 3, "window": 750}, prio=3)
    dadd("bayes_updown", [sym], {}, prio=2)
    dadd("q_learning", [sym], {}, prio=2)
for sym in ("SPY", "QQQ", "IWM"):
    dadd("hmm_regime", [sym], {}, prio=2)
dadd("hmm_regime", ["TQQQ"], {}, prio=3)
for a, b in (("XLK", "QQQ"), ("SMH", "XLK"), ("SPY", "DIA"), ("IWM", "SPY"), ("XLY", "XLP"), ("GLD", "GDX"),
             ("EFA", "EEM"), ("XLE", "XOP"), ("GLD", "SLV"), ("XLF", "KRE")):
    dadd("kalman_pairs", [a, b], {"a": a, "b": b}, prio=2, label=f"{a}_{b}")
for model in ML_MODELS:
    for sym in ("SPY", "QQQ"):
        dadd("wf_model", [sym], {"model": model}, prio=2)

# ---------------------------------------------------------------- 357-380 rates, credit, volatility; 420-421 spreads
for num, den, ro in (("TLT", "SHY", "SPY"), ("IEF", "SHY", "SPY"), ("HYG", "LQD", "SPY"), ("LQD", "IEF", "SPY"),
                     ("HYG", "IEF", "QQQ"), ("TLT", "SHY", "QQQ")):
    for inv in (False,):
        dadd("ratio_regime", [num, den, ro, "IEF"], {"num": num, "den": den, "n": 50, "risk_on": [ro], "risk_off": ["IEF"]},
             prio=2, trade=[ro, "IEF"], label=f"{num}_{den}_{ro}")
for ro in (["SPY"], ["QQQ"], ["UPRO"], ["TQQQ"]):
    for off in (["IEF"], ["SHY"]):
        dadd("vrp_switch", ["^VIX", "SPY"] + ro + off, {"risk_on": ro, "risk_off": off}, prio=2, trade=ro + off,
             label=f"{ro[0]}_{off[0]}")
for a, b in (("GLD", "SLV"), ("XLE", "USO"), ("XOP", "USO"), ("XME", "GDX")):
    dadd("pairs_ols", [a, b], {"a": a, "b": b}, prio=3, label=f"{a}_{b}")

# ---------------------------------------------------------------- intraday versions
I2 = ("SPY", "QQQ")
INTRA = [("pa_osc_rule", {"ind": "rsi", "mode": "level", "short": True}), ("pa_osc_rule", {"ind": "cci", "mode": "level", "short": True}),
         ("pa_osc_rule", {"ind": "stoch", "mode": "signal", "short": True}), ("pa_osc_rule", {"ind": "macd_hist", "mode": "zero", "short": True}),
         ("pa_ma_rule", {"kind": "ema", "mode": "pullback", "fast": 20, "slow": 50, "side": "both"}),
         ("pa_ma_rule", {"kind": "hma", "mode": "trend", "n": 20, "side": "both"}),
         ("pa_chart_pattern", {"pattern": "double_bottom"}), ("pa_chart_pattern", {"pattern": "inverse_head_shoulders"}),
         ("pa_chart_pattern", {"pattern": "asc_triangle"}), ("pa_flag_pattern", {"short": True}),
         ("pa_fib_rule", {"mode": "ote", "lo": 0.62, "hi": 0.79, "short": True}), ("pa_harmonic", {"pattern": "abcd", "short": True}),
         ("pa_bar_breakout", {"kind": "inside_day", "short": True}), ("pa_bar_breakout", {"kind": "nr4", "short": True}),
         ("pa_bar_breakout", {"kind": "turtle_soup", "short": True}),
         ("pa_vsa_signal", {"signal": "stopping_volume", "short": True}), ("pa_wyckoff", {"event": "spring", "short": True}),
         ("pa_ict_zone", {"model": "ifvg", "short": True}), ("pa_ict_zone", {"model": "bpr", "short": True}),
         ("pa_liquidity_pool", {"short": True}), ("pa_ict_2022", {"short": True}), ("pa_rsi_failure_swing", {"short": True}),
         ("pa_parabolic_sar", {"short": True}), ("pa_atr_rule", {"short": True})]
for rule, p in INTRA:
    for sym in I2:
        for tf in ("15m", "1h"):
            iadd(rule, sym, tf, p, prio=2 if tf == "15m" else 3)
for rule in ("pa_fvg_retrace", "pa_ict_2022", "pa_order_block"):
    for sym in I2:
        iadd(rule, sym, "5m", {"short": True, "bias": "daily"}, prio=2)
for sym in I2 + ("IWM",):
    for tf in ("1m", "5m"):
        iadd("pa_ma_rule", sym, tf, {"kind": "ema", "mode": "cross", "fast": 9, "slow": 21, "side": "both"}, prio=3)   # 9 EMA scalping
    for tf in ("5m", "15m", "30m"):
        iadd("ib_breakout", sym, tf, {}, prio=2)
        iadd("ib_breakout", sym, tf, {"mode": "fade"}, prio=3)
        iadd("opening_drive", sym, tf, {}, prio=2)
        iadd("gap_and_go", sym, tf, {}, prio=2)
        iadd("hod_breakout", sym, tf, {}, prio=2)
    for tf in ("15m", "30m"):
        iadd("dev_poc", sym, tf, {}, prio=3)


def overlay_ideas(existing: dict):
    """Exits and sizing (463-489) on the 20 best tested daily single-rule ideas."""
    tested = [e for e in existing.values() if not e.get("timeframe") and e.get("family") not in ("blend",)
              and (e.get("result") or {}).get("sharpe") is not None and not e.get("overlays")]
    tested.sort(key=lambda e: -(e["result"]["sharpe"] or -9))
    for e in tested[:20]:
        for ov in ("chandelier", "time_exit", "breakeven", "scale_in", "scale_out", "kelly", "atr_size", "atr_filter"):
            nm = f"c5_ov_{ov}_{e['name']}"[:120]
            if nm in _names:
                continue
            dadd(e["family"], e["symbols"], e.get("params") or {}, prio=1, trade=e.get("trade_symbols") or None,
                 overlays=[ov], name=nm, kind="exit")
            entries[-1]["summary"] = f"{e['summary']} With the {ov.replace('_', ' ')} overlay (categories 463-489)."
            entries[-1]["parent"] = e["name"]


def main():
    existing = {}
    if OUT.exists():
        for line in OUT.read_text().splitlines():
            if line.strip():
                x = json.loads(line)
                existing[x["name"]] = x
    overlay_ideas(existing)
    taken = {p.stem for p in (ROOT / "strategies").glob("*/*.py")}
    for e in entries:
        assert e["family"] in FAMILIES or e.get("rule") in RULES, e["name"]
    next_id = max([x.get("id", 0) for x in existing.values()] + [0]) + 1
    added, seen = [], set()
    with OUT.open("a") as fh:
        for e in entries:
            if e["name"] in existing or e["name"] in taken or e["name"] in seen:
                continue
            seen.add(e["name"])
            fh.write(json.dumps({"id": next_id, "added": date.today().isoformat(), **e, "status": "queued"}) + "\n")
            next_id += 1
            added.append(e)
    daily = sum(1 for e in added if not e.get("timeframe"))
    print(f"generated {len(entries)}; added {len(added)} ({daily} daily, {len(added) - daily} intraday); "
          f"backlog size {len(existing) + len(added)}")


if __name__ == "__main__":
    main()
