"""Builds research/backlog.jsonl: the queue of strategy ideas the pipeline tests on its own.

Each entry = one published rule (a family in autotrader/families.py) applied to one market with the
source's own settings, optionally with a risk overlay. Run once; re-running only ADDS entries whose
name is new, so statuses already written by the pipeline are kept.

    python research/backlog_seed.py
"""
from __future__ import annotations

import inspect
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "backlog.jsonl"
sys.path.insert(0, str(ROOT))
from autotrader.families import FAMILIES  # noqa: E402
from autotrader.universes import KIND, U, UNAME  # noqa: E402

D = "https://doi.org/"
SRC = {
    "sma_trend": ("Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007)", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"),
    "sma_cross": ("Brock, Lakonishok & LeBaron, 'Simple Technical Trading Rules' (J. Finance 1992)", D + "10.1111/j.1540-6261.1992.tb04681.x"),
    "sma_band": ("Brock, Lakonishok & LeBaron (1992) band filter; Faber (2007)", D + "10.1111/j.1540-6261.1992.tb04681.x"),
    "tsmom": ("Moskowitz, Ooi & Pedersen, 'Time Series Momentum' (JFE 2012)", D + "10.1016/j.jfineco.2011.11.003"),
    "trend_ensemble": ("Hurst, Ooi & Pedersen, 'A Century of Evidence on Trend-Following Investing' (2017)", "https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing"),
    "donchian": ("Szakmary, Shen & Sharma, 'Trend-following trading strategies in commodity futures' (JBF 2010); Turtle rules", D + "10.1016/j.jbankfin.2009.08.004"),
    "bollinger_breakout": ("Bollinger, 'Bollinger on Bollinger Bands' (2001); Lento & Gradojevic (2007)", ""),
    "keltner_breakout": ("Keltner (1960) channels as revised by Raschke; Kaufman, 'Trading Systems and Methods'", ""),
    "macd_trend": ("Chong & Ng, 'Technical analysis and the London stock exchange: MACD and RSI rules' (AEL 2008)", D + "10.1080/13504850600993598"),
    "regression_trend": ("Clenow, 'Stocks on the Move' (2015): regression-slope x R-squared momentum", ""),
    "efficiency_trend": ("Kaufman, 'Trading Systems and Methods': efficiency ratio", ""),
    "drawdown_control": ("Grossman & Zhou, 'Optimal investment strategies for controlling drawdowns' (Math. Finance 1993)", D + "10.1111/j.1467-9965.1993.tb00044.x"),
    "channel_position": ("Clenow, 'Following the Trend' (2013): channel position as exposure", ""),
    "rsi_reversion": ("Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008)", ""),
    "cumulative_rsi": ("Connors & Alvarez, 'High Probability ETF Trading' (2009): cumulative RSI", ""),
    "ibs_reversion": ("Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014)", "https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"),
    "ibs_rsi_combo": ("Pagonidis (NAAIM 2014) IBS combined with Connors RSI(2)", "https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"),
    "pctb_reversion": ("Connors & Alvarez, 'High Probability ETF Trading' (2009): %b strategy", ""),
    "double_seven": ("Connors & Alvarez, 'Short Term Trading Strategies That Work' (2008): Double 7s", ""),
    "three_day_lows": ("Connors & Alvarez, 'High Probability ETF Trading' (2009): 3-day high/low method", ""),
    "down_streak": ("Lo & MacKinlay (RFS 1990) short-horizon reversal; Connors consecutive-down-days rule", D + "10.1093/rfs/3.2.175"),
    "zscore_reversion": ("Lo & MacKinlay, 'When are contrarian profits due to stock market overreaction?' (RFS 1990)", D + "10.1093/rfs/3.2.175"),
    "williams_r": ("Williams, %R oscillator (1973); Connors & Alvarez (2008)", ""),
    "stochastic_reversion": ("Lane stochastic oscillator; Kaufman, 'Trading Systems and Methods'", ""),
    "pullback_in_trend": ("Connors & Alvarez (2008): buy pullbacks above the 200-day", ""),
    "lower_band_touch": ("Bollinger (2001): close below the lower band", ""),
    "capitulation": ("Campbell, Grossman & Wang, 'Trading Volume and Serial Correlation in Stock Returns' (QJE 1993)", D + "10.2307/2118454"),
    "vol_spike_reversion": ("Nagel, 'Evaporating Liquidity' (RFS 2012): reversal pays most when volatility spikes", D + "10.1093/rfs/hhs066"),
    "gap_down_reversion": ("Caporale & Plastun, 'Price gaps: another market anomaly?' (2017)", D + "10.1080/10293523.2017.1333563"),
    "nr7_breakout": ("Crabel, 'Day Trading with Short Term Price Patterns' (1990): NR7 inside day", ""),
    "weekly_low_reversion": ("Connors & Alvarez (2009): close below the prior week's low", ""),
    "turnaround_tuesday": ("Abraham & Ikenberry, 'The Individual Investor and the Weekend Effect' (JFQA 1994)", D + "10.2307/2331130"),
    "turn_of_month": ("McConnell & Xu, 'Equity Returns at the Turn of the Month' (FAJ 2008)", D + "10.2469/faj.v64.n2.11"),
    "mid_month_payday": ("Ogden, 'Turn-of-Month Evaluations of Liquid Profits and Stock Returns' (J. Finance 1990)", D + "10.1111/j.1540-6261.1990.tb02427.x"),
    "opex_week": ("Quantpedia, 'Option-Expiration Week Effect' (Stivers & Sun 2013)", "https://quantpedia.com/strategies/option-expiration-week-effect"),
    "day_of_week": ("French, 'Stock Returns and the Weekend Effect' (JFE 1980)", D + "10.1016/0304-405X(80)90021-5"),
    "seasonal_switch": ("Bouman & Jacobsen, 'The Halloween Indicator' (AER 2002); Jacobsen & Visaltanachoti (2009)", D + "10.1257/000282802762024683"),
    "month_end_rebalance_flow": ("Harvey, Mazzoleni & Melone, 'The Unintended Consequences of Rebalancing' (NBER 2025)", "https://www.nber.org/papers/w33554"),
    "fomc_cycle": ("Cieslak, Morse & Vissing-Jorgensen, 'Stock Returns over the FOMC Cycle' (J. Finance 2019)", D + "10.1111/jofi.12818"),
    "same_month_seasonality": ("Heston & Sadka, 'Seasonality in the cross-section of stock returns' (JFE 2008); Quantpedia sector seasonality", "https://quantpedia.com/front-running-seasonality-in-us-stock-sectors/"),
    "xs_momentum": ("Moskowitz & Grinblatt, 'Do Industries Explain Momentum?' (J. Finance 1999); Faber (2010)", D + "10.1111/0022-1082.00146"),
    "xs_riskadj_momentum": ("Barroso & Santa-Clara, 'Momentum has its moments' (JFE 2015); risk-adjusted ranking", D + "10.1016/j.jfineco.2014.11.010"),
    "xs_13612w": ("Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017)", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"),
    "xs_low_vol": ("Baker, Bradley & Wurgler, 'Benchmarks as Limits to Arbitrage: the low-volatility anomaly' (FAJ 2011)", D + "10.2469/faj.v67.n1.4"),
    "xs_reversal": ("Lehmann, 'Fads, Martingales, and Market Efficiency' (QJE 1990): weekly reversal", D + "10.2307/2937816"),
    "xs_52w_high": ("George & Hwang, 'The 52-Week High and Momentum Investing' (J. Finance 2004)", D + "10.1111/j.1540-6261.2004.00695.x"),
    "xs_frog_in_pan": ("Da, Gurun & Warachka, 'Frog in the Pan: Continuous Information and Momentum' (RFS 2014)", D + "10.1093/rfs/hhu003"),
    "xs_residual_momentum": ("Blitz, Huij & Martens, 'Residual Momentum' (J. Empirical Finance 2011)", D + "10.1016/j.jempfin.2011.01.003"),
    "xs_long_term_reversal": ("De Bondt & Thaler (1985); Balvers, Wu & Gilliland, country mean reversion (J. Finance 2000)", D + "10.1111/0022-1082.00228"),
    "xs_momentum_acceleration": ("Gettleman & Marks, 'Acceleration Strategies' (2006); Chen & Yu momentum acceleration", ""),
    "xs_momentum_trend_gate": ("Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016): avoid momentum in bear markets", D + "10.1016/j.jfineco.2015.12.002"),
    "generalized_momentum": ("Keller & van Putten, 'Generalized Momentum and Flexible Asset Allocation' (SSRN 2012)", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735"),
    "protective_aa": ("Keller & Keuning, 'Protective Asset Allocation' (SSRN 2016)", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"),
    "vigilant_aa": ("Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017)", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"),
    "canary_aa": ("Keller & Keuning, DAA (SSRN 2018) and Keller, 'Relative and Absolute Momentum in Times of Rising/Low Yields: BAA' (SSRN 2022)", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4166845"),
    "risk_parity_trend": ("Clare, Seaton, Smith & Thomas, 'The trend is our friend: risk parity, momentum and trend following' (JBEF 2016)", D + "10.1016/j.jbef.2016.01.002"),
    "min_variance_trend": ("Clarke, de Silva & Thorley, 'Minimum-Variance Portfolios' (JPM 2006); Keller, Elastic Asset Allocation", D + "10.3905/jpm.2006.661366"),
    "relative_strength_switch": ("Antonacci, 'Dual Momentum Investing' (2014); relative + absolute momentum", "https://www.optimalmomentum.com/"),
    "ratio_regime": ("Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation", D + "10.1257/aer.102.4.1692"),
    "lead_lag": ("Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007)", D + "10.1016/j.jfineco.2005.09.010"),
    "vol_regime": ("Moreira & Muir, 'Volatility-Managed Portfolios' (J. Finance 2017); Harvey et al., 'The Impact of Volatility Targeting' (JPM 2018)", "https://www.nber.org/papers/w22208"),
    "trend_and_vol": ("Faber (2007) trend filter combined with Moreira & Muir (2017) volatility timing", "https://www.nber.org/papers/w22208"),
    "breadth_regime": ("Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017)", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"),
    "breadth_scaled": ("Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure", "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"),
    "stock_bond_corr_regime": ("Ilmanen, 'Stock-Bond Correlations' (J. Fixed Income 2003)", D + "10.3905/jfi.2003.319353"),
    "pairs_reversion": ("Gatev, Goetzmann & Rouwenhorst, 'Pairs Trading' (RFS 2006)", D + "10.1093/rfs/hhj020"),
    "xs_ma_distance": ("Avramov, Kaplanski & Subrahmanyam, 'Moving Average Distance as a Predictor of Equity Returns' (Rev. Financial Economics 2021)", "https://ideas.repec.org/a/wly/revfec/v39y2021i2p127-145.html"),
    "xs_low_max": ("Bali, Cakici & Whitelaw, 'Maxing Out: Stocks as Lotteries and the Cross-Section of Expected Returns' (JFE 2011)", "https://econpapers.repec.org/RePEc:eee:jfinec:v:99:y:2011:i:2:p:427-446"),
    "cross_asset_tsmom": ("Pitkajarvi, Suominen & Vaittinen, 'Cross-asset signals and time series momentum' (JFE 2020)", "https://research.vu.nl/en/publications/cross-asset-signals-and-time-series-momentum/"),
}
WHY = {  # one-line economic reason per family
    "trend": "investors under-react to news, then herd, so trends persist for months",
    "mr": "liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce",
    "cal": "predictable cash flows (payroll, rebalancing, options hedging, central bank news) move prices on known dates",
    "xs": "the relative winners keep winning as capital flows follow performance",
    "regime": "other markets (credit, bonds, breadth, volatility) signal risk before stocks fall",
    "pairs": "two closely related ETFs drift apart on temporary flows and then converge",
}
OV_TXT = {"vol_target": "positions sized to 10% target volatility", "market_trend": "only while SPY is above its 200-day",
          "crash_vol": "half size when market volatility is in its top 20%"}

entries: list[dict] = []


def add(family, uni, summary, params=None, overlays=(), short=None, prio=2, symbols=None, trade=None, tag=""):
    syms = list(symbols or U[uni])
    ovs = list(overlays)
    if any((o if isinstance(o, str) else o[0]) in ("market_trend", "crash_vol") for o in ovs) and "SPY" not in syms:
        trade = trade or list(syms)  # SPY is needed as a signal only
        syms = syms + ["SPY"]
    nm = (short or family) + ("_" + uni if uni else "") + (("_" + tag) if tag else "")
    for o in ovs:
        nm += {"vol_target": "_vt", "market_trend": "_mt", "crash_vol": "_cv"}[o if isinstance(o, str) else o[0]]
    ov_txt = "; ".join(OV_TXT[o if isinstance(o, str) else o[0]] for o in ovs)
    src, url = SRC[family]
    entries.append({
        "name": nm, "family": family, "core_idea": family, "symbols": syms,
        **({"trade_symbols": trade} if trade else {}),
        "params": params or {}, "overlays": ovs,
        "summary": summary + (f" ({ov_txt})" if ov_txt else "") + f" on {UNAME.get(uni, uni)}.",
        "why": WHY[KIND[family]], "source": src, "url": url, "priority": prio,
    })


# ---------------- mean reversion: best prior result family (IBS 0.96 Sharpe), so most variants live here
MR = [
    ("rsi_reversion", "rsi2", "Buy when RSI(2) < 10 above the 200-day, sell when RSI(2) > 70", {}),
    ("cumulative_rsi", "cumrsi", "Buy when 2-day cumulative RSI(2) < 35 above the 200-day, sell on RSI(2) > 65", {}),
    ("ibs_rsi_combo", "ibs_rsi", "Buy when IBS < 0.25 AND RSI(2) < 25 above the 200-day; exit on IBS > 0.75 or RSI > 70", {}),
    ("pctb_reversion", "pctb", "Buy after 3 closes with Bollinger %b < 0.2 above the 200-day, sell at %b > 0.8", {}),
    ("double_seven", "double7", "Buy a 7-day closing low above the 200-day, sell at a 7-day closing high", {}),
    ("three_day_lows", "3day_lows", "Buy after 3 lower highs and lower lows below the 5-day average (above the 200-day), sell above the 5-day", {}),
    ("down_streak", "down3", "Buy after 3 straight down closes above the 200-day, sell on the first up close", {}),
    ("zscore_reversion", "zscore", "Buy when price is 1.5 std below its 10-day mean (above the 200-day), sell at the mean", {}),
    ("williams_r", "willr", "Buy when Williams %R(10) < -90 above the 200-day, sell above -30", {}),
    ("stochastic_reversion", "stoch", "Buy when Stochastic %K(14) < 10 above the 200-day, sell above 60", {}),
    ("pullback_in_trend", "pullback5", "Buy a 5% pullback from the 10-day high above the 200-day, sell at a new 10-day high", {}),
    ("lower_band_touch", "lowerbb", "Buy a close below the lower 20-day Bollinger band, sell at the middle band", {}),
    ("capitulation", "capit", "Buy a 2-sigma down day on 1.5x normal volume, hold 5 days", {}),
    ("vol_spike_reversion", "volspike", "Buy when 5-day volatility is in its top 10% for the year and price is under its 10-day average; sell above it", {}),
    ("gap_down_reversion", "gapdown", "Buy a gap down below yesterday's low that closes red, above the 200-day; sell above yesterday's high", {}),
    ("nr7_breakout", "nr7", "Buy an NR7 inside day above the 200-day, sell on a close above the prior high", {}),
    ("weekly_low_reversion", "weeklow", "Buy a close below last week's low above the 200-day, sell above the prior day's high", {}),
    ("turnaround_tuesday", "turn_tue", "Buy a down Monday close above the 200-day, sell Tuesday's close", {}),
    ("ibs_reversion", "ibs_trend", "IBS < 0.2 entry only above the 200-day; exit IBS > 0.8 or 5 days", {"trend": 200}),
]
for fam, short, text, p in MR:
    for uni in ["idx", "spy", "qqq", "iwm"]:
        for ovs in ([], ["vol_target"], ["crash_vol"]):
            if uni != "idx" and ovs == ["crash_vol"]:
                continue
            prio = 1 if (uni == "idx" and ovs) else 2 if uni == "idx" else 3
            add(fam, uni, text, p, ovs, short, prio)
    for uni in ["sectors", "countries"]:
        add(fam, uni, text, p, ["vol_target"], short, 3)
    # bonds rarely sit below a 200-day for long stretches the way stocks do, so drop the trend filter
    tp = {**p, "trend": 0} if "trend" in inspect.signature(FAMILIES[fam]).parameters else p
    add(fam, "tlt", text.replace(" above the 200-day", "").replace(" (above the 200-day)", ""), tp, ["vol_target"], short, 4)
# the hand-written IBS near-miss (Sharpe 0.96) as a backlog idea, so the evolver can breed from it
add("ibs_reversion", "idx", "Buy when IBS < 0.2, sell when IBS > 0.8 or after 5 days (the seed ibs_mean_reversion rule)",
    {}, [], "ibs_plain", 1)
add("ibs_reversion", "idx", "IBS < 0.2 entry, IBS > 0.8 exit, sized to 15% target volatility (the seed vol_managed_ibs rule)",
    {}, [["vol_target", {"target": 0.15}]], "ibs_plain15", 1)
# IBS on other markets (original seed only tested equity indices)
for uni in ["sectors", "countries", "bonds", "commod", "gld", "eem", "efa"]:
    add("ibs_reversion", uni, "Buy when the close is in the bottom 20% of the day's range (IBS < 0.2), sell when IBS > 0.8 or after 5 days",
        {}, ["vol_target"], "ibs", 2)

# ---------------- trend following, per asset
TR = [
    ("sma_trend", "sma200", "Hold each ETF while it closes above its 200-day average", {"n": 200}),
    ("sma_trend", "sma10m", "Faber timing: hold each ETF above its 10-month (210-day) average, checked monthly", {"n": 210, "freq": "M"}),
    ("sma_cross", "golden_cross", "Hold while the 50-day average is above the 200-day", {}),
    ("sma_band", "sma_band", "Hold above the 200-day with a 2% band to cut whipsaws", {}),
    ("tsmom", "tsmom12", "Hold each ETF whose 12-month return (skip last month) is positive, monthly", {"n": 252, "skip": 21}),
    ("trend_ensemble", "trend_ens", "Exposure = share of 1/3/6/12-month returns that are positive, weekly", {}),
    ("donchian", "donchian55", "Turtle breakout: buy a 55-day high, sell a 20-day low", {}),
    ("donchian", "donchian20", "Short Turtle breakout: buy a 20-day high, sell a 10-day low", {"entry": 20, "exit": 10}),
    ("bollinger_breakout", "bb_breakout", "Buy a close above the upper 20-day band, sell at the middle band", {}),
    ("keltner_breakout", "keltner", "Buy a close above EMA(20)+2 ATR, sell below the EMA", {}),
    ("macd_trend", "macd", "Hold while MACD(12,26) is above its signal line and above zero", {}),
    ("regression_trend", "regslope", "Hold while the 90-day log-price regression slope is positive with R-squared > 0.5", {}),
    ("efficiency_trend", "effratio", "Buy when Kaufman's 20-day efficiency ratio > 0.3 (clean uptrend), sell when it turns negative", {}),
    ("drawdown_control", "ddcontrol", "Hold, but step out after a 10% drawdown from the 1-year high until price retakes the 50-day", {}),
    ("channel_position", "channel_pos", "Exposure = position inside the 6-month high-low channel when in the upper half, weekly", {}),
]
for fam, short, text, p in TR:
    for uni, prio in [("multi", 1), ("faber5", 2), ("sectors", 2), ("countries", 3), ("commod", 3), ("bonds", 3),
                      ("industries", 4)]:
        add(fam, uni, text, p, [], short, prio)
    add(fam, "multi", text, p, ["vol_target"], short, 1)
    add(fam, "sectors", text, p, ["vol_target"], short, 3)

# ---------------- rotation / cross-sectional
XS = [
    ("xs_momentum", "mom12_1", "Hold the top 3 by 12-month return skipping the last month, monthly", {}),
    ("xs_momentum", "mom3", "Hold the top 3 by 3-month return, monthly", {"n": 63, "skip": 0}),
    ("xs_momentum", "mom6_abs", "Hold the top 3 by 6-month return if positive, monthly", {"n": 126, "skip": 0, "abs_filter": True}),
    ("xs_riskadj_momentum", "sharpe_mom", "Hold the top 3 by 6-month return / volatility if positive, monthly", {}),
    ("xs_13612w", "mom13612w", "Hold the top 3 by Keller's 13612W momentum if positive, monthly", {}),
    ("xs_low_vol", "lowvol", "Hold the 3 least volatile (63-day) ETFs, monthly", {}),
    ("xs_52w_high", "near_high", "Hold the 3 ETFs closest to their 52-week high, monthly", {}),
    ("xs_frog_in_pan", "frog", "Hold top 3 momentum ETFs whose gains came in many small steps (frog in the pan), monthly", {}),
    ("xs_residual_momentum", "resid_mom", "Hold the top 3 by 12-month SPY-residual momentum / residual vol, monthly", {}),
    ("xs_momentum_acceleration", "mom_accel", "Hold the top 3 by momentum acceleration (6m return minus prior 6m), monthly", {}),
    ("xs_momentum_trend_gate", "mom_gate", "Top 3 by 6-month return only while SPY is above its 200-day; else cash", {}),
    ("generalized_momentum", "faa", "Keller FAA: rank on 4-month momentum, low vol and low correlation; hold top 3 if positive", {}),
    ("xs_reversal", "week_rev", "Buy the 2 worst performers of the past week, rebalance weekly", {}),
    ("xs_long_term_reversal", "lt_rev", "Buy the 3 worst 3-year performers (skip last year), monthly", {}),
    ("same_month_seasonality", "seasonal_xs", "Hold the 3 ETFs with the best average return in the coming calendar month over the last 5 years", {}),
]
XS_UNI = {"sectors": 1, "countries": 1, "multi": 1, "global_eq": 2, "industries": 2, "style": 3, "factors": 3,
          "bonds": 3, "commod": 3, "faber5": 3}
for fam, short, text, p in XS:
    for uni, prio in XS_UNI.items():
        pp = dict(p)
        if uni == "faber5" or uni == "factors" or uni == "commod":
            pp["top_k"] = 2
        if fam == "xs_residual_momentum" and uni in ("bonds", "commod"):
            continue
        syms = U[uni] + (["SPY"] if fam in ("xs_residual_momentum", "xs_momentum_trend_gate") and "SPY" not in U[uni] else [])
        trade = U[uni] if syms != U[uni] else None
        if trade:
            pp["risky"] = U[uni]
        add(fam, uni, text.replace("top 3", f"top {pp.get('top_k', 3)}"), pp, [], short, prio, symbols=syms, trade=trade)
    # weekly-rebalanced versions on sectors (more trades, faster reaction)
    gate = fam in ("xs_residual_momentum", "xs_momentum_trend_gate")
    sp = {**p, "risky": U["sectors"]} if gate else p
    ss = U["sectors"] + (["SPY"] if gate else [])
    st = U["sectors"] if gate else None
    if fam not in ("xs_reversal", "same_month_seasonality", "xs_long_term_reversal", "xs_residual_momentum"):
        add(fam, "sectors", text.replace("monthly", "weekly"), {**sp, "freq": "W"}, [], short, 2, symbols=ss, trade=st, tag="wk")
    if fam != "xs_momentum_trend_gate":
        add(fam, "sectors", text, sp, ["market_trend"], short, 2, symbols=ss, trade=st)

# ---------------- tactical allocation models with safe assets
SAFE = ["IEF", "SHY", "TLT"]
for uni, prio in [("multi", 1), ("global_eq", 1), ("sectors", 2), ("countries", 2), ("faber5", 2)]:
    risky = [x for x in U[uni] if x not in SAFE]
    syms = list(dict.fromkeys(U[uni] + ["IEF", "SHY"]))
    add("protective_aa", uni, "Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average",
        {"risky": risky, "safe": ["IEF"], "top_k": min(6, len(risky) // 2 or 1)}, [], "paa", prio, symbols=syms)
    add("canary_aa", uni, "Keller DAA/BAA: hold the top 4 by 13612W momentum; each canary (EEM, IEF) with negative momentum moves half the book to the best of SHY/IEF/LQD",
        {"risky": risky, "canary": ["EEM", "IEF"], "safe": ["SHY", "IEF", "LQD"]}, [], "canary", prio,
        symbols=list(dict.fromkeys(syms + ["EEM", "LQD"])), trade=list(dict.fromkeys(risky + ["SHY", "IEF", "LQD"])))
    add("xs_13612w", uni, "Top 3 by 13612W momentum; slots with negative momentum go to IEF/SHY",
        {"risky": risky, "safe": ["IEF", "SHY"]}, [], "mom13612w_safe", prio, symbols=syms)
    add("risk_parity_trend", uni, "Inverse-volatility weights across assets above their 200-day; downtrending share goes to cash",
        {}, [], "rp_trend", prio)
    add("min_variance_trend", uni, "Long-only minimum-variance (shrunk covariance) across assets above their 200-day, monthly",
        {}, [], "minvar_trend", prio + 1)
    add("generalized_momentum", uni, "Keller FAA with IEF as the safe slot when momentum is negative",
        {"risky": risky, "safe": ["IEF"]}, [], "faa_safe", prio + 1, symbols=syms)
for risky, safe, tag in [(["SPY", "EFA", "EEM", "IEF"], ["LQD", "IEF", "SHY"], "g4"),
                         (["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "LQD", "HYG"], ["LQD", "IEF", "SHY"], "g12"),
                         (["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"], ["IEF", "SHY", "TLT"], "sectors")]:
    for breadth in (1, 2):
        for k in (1, 2):
            add("vigilant_aa", "", f"Keller VAA: hold the top {k} risky asset(s) by 13612W momentum only if fewer than {breadth} risky asset(s) are negative, else the best defensive bond ETF",
                {"risky": risky, "safe": safe, "top_k": k, "breadth": breadth}, [], f"vaa_{tag}_b{breadth}k{k}", 1 if tag == "g4" else 2,
                symbols=list(dict.fromkeys(risky + safe)))

# ---------------- regime / inter-market switches
PAIRS_RS = [("SPY", "TLT"), ("SPY", "EFA"), ("QQQ", "IWM"), ("SPY", "GLD"), ("EEM", "EFA"), ("XLY", "XLP"),
            ("SPY", "IEF"), ("TLT", "GLD"), ("IWD", "IWF"), ("HYG", "IEF"), ("QQQ", "TLT"), ("IWM", "SPY")]
for a, b in PAIRS_RS:
    for n, freq in [(63, "W"), (21, "W")]:
        add("relative_strength_switch", "", f"Hold whichever of {a} or {b} has the higher {n}-day return, weekly",
            {"a": a, "b": b, "n": n, "freq": freq}, [], f"rs_{a.lower()}_{b.lower()}_{n}", 2, symbols=[a, b])
    add("relative_strength_switch", "", f"Hold the stronger of {a}/{b} over 63 days only if its return is positive, else SHY",
        {"a": a, "b": b, "n": 63, "freq": "W", "abs_filter": True}, [], f"rs_abs_{a.lower()}_{b.lower()}", 1,
        symbols=[a, b, "SHY"])

RATIOS = [("HYG", "IEF", "credit (HYG/IEF)"), ("XLY", "XLP", "cyclical/defensive (XLY/XLP)"), ("IWM", "SPY", "small/large (IWM/SPY)"),
          ("DBC", "IEF", "inflation (DBC/IEF)"), ("TIP", "IEF", "breakeven inflation (TIP/IEF)"), ("SPY", "TLT", "stocks/bonds (SPY/TLT)"),
          ("XLI", "XLU", "industrials/utilities (XLI/XLU)"), ("EEM", "SPY", "EM/US (EEM/SPY)"), ("SLV", "GLD", "silver/gold"),
          ("XLF", "XLU", "financials/utilities (XLF/XLU)"), ("KRE", "SPY", "regional banks/SPY"), ("HYG", "LQD", "junk/IG (HYG/LQD)"),
          ("XHB", "SPY", "homebuilders/SPY"), ("SMH", "SPY", "semis/SPY"), ("XRT", "XLP", "retail/staples (XRT/XLP)")]
for num, den, label in RATIOS:
    for n in (50, 200):
        for ro, rf, t in [(["SPY"], ["IEF"], "spy"), (["QQQ"], ["IEF"], "qqq")] if n == 50 else [(["SPY"], ["IEF"], "spy")]:
            syms = list(dict.fromkeys([num, den] + ro + rf))
            add("ratio_regime", "", f"Risk-on when the {label} ratio is above its {n}-day average: hold {ro[0]}, else {rf[0]}",
                {"num": num, "den": den, "n": n, "risk_on": ro, "risk_off": rf}, [], f"ratio_{num.lower()}_{den.lower()}_{n}_{t}", 2,
                symbols=syms, trade=list(dict.fromkeys(ro + rf)))
    add("ratio_regime", "", f"Risk-on when {label} is above its 50-day: hold SPY (only above its 200-day), else IEF",
        {"num": num, "den": den, "n": 50, "risk_on": ["SPY"], "risk_off": ["IEF"]}, ["market_trend"],
        f"ratio_{num.lower()}_{den.lower()}_50_spy", 1, symbols=list(dict.fromkeys([num, den, "SPY", "IEF"])), trade=["SPY", "IEF"])

LEADS = [("XLF", False, "financials"), ("IWM", False, "small caps"), ("HYG", False, "high-yield credit"), ("XHB", False, "homebuilders"),
         ("XRT", False, "retailers"), ("XME", False, "metals & mining"), ("TLT", True, "long Treasuries (inverted)"),
         ("GLD", True, "gold (inverted)"), ("KRE", False, "regional banks"), ("SMH", False, "semiconductors"),
         ("EEM", False, "emerging markets"), ("XLY", False, "consumer discretionary"), ("DBC", True, "commodities (inverted)"),
         ("XLU", True, "utilities (inverted)"), ("LQD", False, "IG credit")]
for lead, inv, label in LEADS:
    for n in (5, 20, 63):
        syms = list(dict.fromkeys([lead, "SPY", "SHY"]))
        add("lead_lag", "", f"Hold SPY when {label} rose{' (fell)' if inv else ''} over the last {n} days, else SHY",
            {"leader": lead, "n": n, "risk_on": ["SPY"], "risk_off": ["SHY"], "invert": inv}, [], f"lead_{lead.lower()}_{n}",
            2 if n == 20 else 3, symbols=syms, trade=["SPY", "SHY"])

for on, ro, rf in [("SPY", ["SPY"], ["IEF"]), ("SPY", ["SPY"], ["SHY"]), ("QQQ", ["QQQ"], ["IEF"]), ("IWM", ["IWM"], ["IEF"]),
                   ("EFA", ["EFA"], ["IEF"]), ("EEM", ["EEM"], ["IEF"]), ("SPY", ["SPY", "QQQ"], ["TLT", "GLD"]),
                   ("TLT", ["TLT"], ["SHY"]), ("GLD", ["GLD"], ["SHY"]), ("VNQ", ["VNQ"], ["IEF"])]:
    t = f"{on.lower()}_{'_'.join(x.lower() for x in rf)}"
    syms = list(dict.fromkeys([on] + ro + rf))
    add("vol_regime", "", f"Hold {'/'.join(ro)} when {on}'s 20-day volatility is below its 1-year median, else {'/'.join(rf)}",
        {"on": on, "risk_on": ro, "risk_off": rf}, [], f"volreg_{t}", 2, symbols=syms)
    add("trend_and_vol", "", f"Hold {'/'.join(ro)} when {on} is above its 200-day and volatility is calm (or price is near a 20-day high), else {'/'.join(rf)}",
        {"on": on, "risk_on": ro, "risk_off": rf}, [], f"trendvol_{t}", 1, symbols=syms)

for mem, label in [(U["sectors"], "sectors"), (U["countries"], "countries"), (U["multi"], "multi"), (U["industries"], "industries")]:
    for n, thr in [(200, 0.5), (50, 0.5), (200, 0.7)]:
        add("breadth_regime", "", f"Hold SPY when more than {int(thr*100)}% of {label} are above their {n}-day average, else IEF",
            {"members": mem, "n": n, "threshold": thr, "risk_on": ["SPY"], "risk_off": ["IEF"]}, [],
            f"breadth_{label}_{n}_{int(thr*100)}", 2, symbols=list(dict.fromkeys(mem + ["SPY", "IEF"])), trade=["SPY", "IEF"])
    add("breadth_scaled", "", f"SPY weight = share of {label} above their 200-day (in quarter steps), the rest in IEF",
        {"members": mem, "n": 200}, [], f"breadth_scaled_{label}", 2, symbols=list(dict.fromkeys(mem + ["SPY", "IEF"])), trade=["SPY", "IEF"])

for eq, bond in [("SPY", "TLT"), ("SPY", "IEF"), ("QQQ", "TLT"), ("EFA", "IEF")]:
    add("stock_bond_corr_regime", "", f"60/40 {eq}/{bond} while their 63-day correlation is negative; otherwise half in each only if above its 200-day",
        {"eq": eq, "bond": bond}, [], f"sbcorr_{eq.lower()}_{bond.lower()}", 2, symbols=[eq, bond])

# ---------------- calendar
for uni in ["spy", "idx", "iwm", "tlt", "ief", "gld", "sectors", "countries", "efa", "hyg", "vnq"]:
    add("turn_of_month", uni, "Hold over the last trading day and first 3 days of each month", {}, [], "tom", 2 if uni in ("idx", "iwm", "countries") else 3)
for uni in ["spy", "idx", "tlt"]:
    add("turn_of_month", uni, "Short turn-of-month window: last day + first 2 days", {"before": 1, "after": 2}, ["vol_target"], "tom_short", 3)
    add("mid_month_payday", uni, "Hold around the 15th (semi-monthly payroll inflows)", {}, [], "payday", 3)
    add("opex_week", uni, "Hold only during monthly options-expiration week", {}, [], "opex", 3)
    add("fomc_cycle", uni, "Hold only in even weeks (0, 2, 4, 6) of the FOMC meeting cycle", {}, [], "fomc_even", 2)
for days, label in [((4,), "fri"), ((0,), "mon"), ((2, 3), "wedthu")]:
    add("day_of_week", "spy", f"Hold SPY only on {label} sessions", {"days": list(days)}, [], f"dow_{label}", 4)
    add("day_of_week", "tlt", f"Hold TLT only on {label} sessions", {"days": list(days)}, [], f"dow_{label}", 4)
for eq, bond in [("SPY", "TLT"), ("SPY", "IEF"), ("QQQ", "TLT"), ("IWM", "TLT"), ("EFA", "IEF")]:
    for days in (3, 5, 8):
        add("month_end_rebalance_flow", "", f"Pension rebalancing flows: over the last {days} sessions of each month hold whichever of {eq}/{bond} is behind month-to-date",
            {"equity": eq, "bond": bond, "days": days}, [], f"rebal_flow_{eq.lower()}_{bond.lower()}_{days}d", 1 if (eq, days) == ("SPY", 5) else 2,
            symbols=[eq, bond])
for risky, safe, months, label in [(["XLY", "XLI", "XLB", "XLK"], ["XLP", "XLU", "XLV"], (11, 12, 1, 2, 3, 4), "cyc_def"),
                                   (["SPY", "QQQ", "IWM"], ["IEF", "TLT"], (11, 12, 1, 2, 3, 4), "halloween_multi"),
                                   (["XLE", "XLB"], ["XLP", "XLU"], (2, 3, 4, 5), "energy_spring"),
                                   (["IWM", "QQQ"], ["SPY"], (11, 12, 1), "smallcap_winter")]:
    add("seasonal_switch", "", f"Hold {'/'.join(risky)} in months {list(months)}, otherwise {'/'.join(safe)}",
        {"risky": risky, "safe": safe, "months": list(months)}, [], f"season_{label}", 3, symbols=risky + safe)

# ---------------- pairs
PAIRS = [("XLY", "XLP"), ("XLK", "QQQ"), ("EFA", "EEM"), ("SPY", "DIA"), ("XLU", "XLP"), ("IEF", "TLT"), ("GLD", "GDX"),
         ("XLE", "XOP"), ("XLF", "KRE"), ("EWA", "EWC"), ("EWG", "EWQ"), ("EWH", "FXI"), ("LQD", "IEF"), ("SPY", "RSP"),
         ("XLV", "IBB"), ("XLB", "XLI"), ("GLD", "SLV"), ("IWM", "MDY"), ("EWS", "EWM"), ("XLK", "SMH")]
for a, b in PAIRS:
    add("pairs_reversion", "", f"Pairs trade {a}/{b}: when the 20-day z-score of their price ratio passes 2, long the cheap leg and short the rich one until it reverts",
        {"a": a, "b": b}, [], f"pair_{a.lower()}_{b.lower()}", 2, symbols=[a, b])
    add("pairs_reversion", "", f"Long-only {a}/{b} pair: buy whichever leg is 2 std cheap on the 20-day ratio z-score until it reverts",
        {"a": a, "b": b, "long_only": True}, [], f"pairlong_{a.lower()}_{b.lower()}", 2, symbols=[a, b])

# ---------------- added 2026-12-08: moving-average distance, MAX (lottery) effect, cross-asset TSMOM
SMALL = ("faber5", "factors", "commod", "style")
for uni, prio in [("sectors", 1), ("countries", 1), ("multi", 1), ("global_eq", 2), ("industries", 2), ("style", 3),
                  ("factors", 3), ("bonds", 3), ("commod", 3), ("faber5", 2)]:
    k = 2 if uni in SMALL else 3
    add("xs_ma_distance", uni, f"Hold the top {k} by 21-day/200-day moving-average ratio (only if above 1), monthly",
        {"top_k": k}, [], "mad", prio)
    add("xs_low_max", uni, f"Hold the {k} ETFs with the smallest biggest-one-day-gain over the last month (avoid lottery-like ETFs), monthly",
        {"top_k": k}, [], "lowmax", prio + 1)
for uni in ("sectors", "countries", "multi"):
    add("xs_ma_distance", uni, "Top 3 by 21-day/200-day moving-average ratio, no absolute filter, monthly",
        {"abs_filter": False}, [], "mad_rel", 2)
    add("xs_ma_distance", uni, "Top 3 by 10-day/200-day moving-average ratio (only if above 1), monthly",
        {"short": 10}, [], "mad10", 2)
    add("xs_ma_distance", uni, "Top 3 by 21-day/100-day moving-average ratio (only if above 1), monthly",
        {"long": 100}, [], "mad100", 3)
    add("xs_ma_distance", uni, "Top 3 by 21-day/200-day moving-average ratio (only if above 1), weekly",
        {"freq": "W"}, [], "mad", 2, tag="wk")
    add("xs_ma_distance", uni, "Top 3 by 21-day/200-day moving-average ratio (only if above 1), monthly",
        {}, ["vol_target"], "mad", 2)
    add("xs_low_max", uni, "Hold the 3 lowest-MAX ETFs (smallest best day last month) among those above their 200-day, monthly",
        {"trend": 200}, [], "lowmax_trend", 2)
    add("xs_low_max", uni, "Hold the 3 lowest-MAX ETFs (smallest best day last month), monthly",
        {}, ["market_trend"], "lowmax", 3)
for uni in ("multi", "global_eq"):
    risky = [x for x in U[uni] if x not in ("IEF", "SHY", "TLT")]
    syms = list(dict.fromkeys(U[uni] + ["IEF"]))
    add("xs_ma_distance", uni, "Top 3 by 21/200-day moving-average ratio; slots without a ratio above 1 go to IEF",
        {"risky": risky, "safe": ["IEF"]}, [], "mad_safe", 1, symbols=syms)
CA = [(["SPY"], "IEF"), (["SPY"], "TLT"), (["QQQ"], "IEF"), (["IWM"], "IEF"), (["EFA"], "IEF"), (["EEM"], "IEF"),
      (["SPY", "EFA", "EEM"], "IEF"), (["SPY", "QQQ", "IWM"], "TLT")]
for eqs, bond in CA:
    tag = "_".join(x.lower() for x in eqs) + "_" + bond.lower()
    for n, prio in [(252, 1), (126, 2), (63, 3)]:
        add("cross_asset_tsmom", "", f"Hold {'/'.join(eqs)} only while both stocks and {bond} beat cash over {n} days; hold {bond} when bonds are up and stocks down; else SHY (monthly)",
            {"equities": eqs, "bond": bond, "cash": "SHY", "n": n}, [], f"xtsmom_{tag}_{n}", prio,
            symbols=list(dict.fromkeys(eqs + [bond, "SHY"])))
    add("cross_asset_tsmom", "", f"Cross-asset time-series momentum on {'/'.join(eqs)} and {bond} (12-month signals), weekly rebalancing",
        {"equities": eqs, "bond": bond, "cash": "SHY", "n": 252, "freq": "W"}, [], f"xtsmom_{tag}_252", 2,
        symbols=list(dict.fromkeys(eqs + [bond, "SHY"])), tag="wk")
    add("cross_asset_tsmom", "", f"Cross-asset time-series momentum on {'/'.join(eqs)} and {bond} (12-month signals)",
        {"equities": eqs, "bond": bond, "cash": "SHY", "n": 252}, ["vol_target"], f"xtsmom_{tag}_252", 2,
        symbols=list(dict.fromkeys(eqs + [bond, "SHY"])))


def main(limit: int = 1000):
    """Add up to `limit` new ideas (names already in the backlog are skipped)."""
    existing = {}
    if OUT.exists():
        for line in OUT.read_text().splitlines():
            if line.strip():
                e = json.loads(line)
                existing[e["name"]] = e
    taken = {p.stem for p in (ROOT / "strategies").glob("*/*.py")}
    seen, uniq = set(), []
    for e in entries:
        if e["name"] in seen or e["name"] in taken or e["name"] in existing:
            continue
        seen.add(e["name"])
        uniq.append(e)
    # order: one entry per rule first (so every published idea gets tested), then by priority tier,
    # round-robin across rules so each batch is a mix; cap any one rule at MAX_PER_RULE entries
    from collections import Counter, defaultdict, deque
    MAX_PER_RULE = 30  # per rule, counting only newly added entries
    uniq.sort(key=lambda e: e["priority"])
    out, used, per = [], set(), Counter()
    for e in uniq:
        if per[e["family"]] == 0:
            out.append(e)
            used.add(e["name"])
            per[e["family"]] += 1
    for tier in sorted({e["priority"] for e in uniq}):
        by = defaultdict(deque)
        for e in uniq:
            if e["priority"] == tier and e["name"] not in used:
                by[e["family"]].append(e)
        while any(by.values()):
            for f in list(by):
                if by[f]:
                    e = by[f].popleft()
                    if per[f] < MAX_PER_RULE:
                        out.append(e)
                        per[f] += 1
    out = out[:limit]
    next_id = max([x.get("id", 0) for x in existing.values()] + [0]) + 1
    added = 0
    for e in out:
        if e["name"] in existing:
            continue
        e = {"id": next_id, "added": date.today().isoformat(), **e, "status": "queued"}
        existing[e["name"]] = e
        next_id += 1
        added += 1
    with OUT.open("w") as fh:
        for e in sorted(existing.values(), key=lambda x: x["id"]):
            fh.write(json.dumps(e) + "\n")
    print(f"candidates generated: {len(uniq)}; kept {len(out)}; added {added}; backlog size {len(existing)}; "
          f"core rules: {len({e['family'] for e in existing.values()})}")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1000)
