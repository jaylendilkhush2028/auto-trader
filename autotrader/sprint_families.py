"""Rule families invented by the 2-hour research sprints (autotrader/sprint.py, Jaylen 2026-12-09).

Every sprint invents one brand-new category of strategy. Its rule goes here as a normal `@family` (so the
pipeline, laptop tester, autogen and blends can all use it), together with:
- a `NEW_CATEGORIES` entry: the category's name, its families, the reason it might work and the source, and
- a sampler in `SAMPLERS`: `fn(rng) -> idea dict` (family, symbols, trade_symbols, params, overlays) that draws
  one random setting from the category's grid. sprint.py uses it to queue the category's share of the next hour.

Same rules as every family: only data up to close t decides the weight held over t+1, |weights| sum <= 1.
"""
from __future__ import annotations

import random

import numpy as np
import pandas as pd

from .families import _rebalance, _sma, _top_k, family

NEW_CATEGORIES: dict[str, dict] = {}
SAMPLERS: dict[str, callable] = {}

SECTORS = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
RISK_ON = ["SPY", "QQQ", "IWM", "DIA", "XLK", "SMH", "SSO", "QLD", "UPRO", "TQQQ"]
RISK_OFF = ["IEF", "TLT", "SHY", "GLD", "cash"]


def _idea(fam: str, members: list[str], on: str, off: str, params: dict, overlays: list) -> dict:
    trade = [on] + ([off] if off != "cash" else [])
    syms = list(dict.fromkeys(members + trade + (["SPY"] if overlays else [])))
    return {"family": fam, "symbols": syms, "trade_symbols": trade, "params": params, "overlays": overlays}


# ---------------------------------------------------------------- sprint 1 (2026-12-09): correlation regime

def implied_avg_corr(rets: pd.DataFrame, n: int) -> pd.Series:
    """Average pairwise correlation of the columns over the last n days, from the equal-weight basket's
    variance (the formula behind CBOE's implied-correlation index, applied to realized returns):
    rho = (N^2 var_p - sum var_i) / ((sum sd_i)^2 - sum var_i)."""
    k = rets.shape[1]
    var_p = rets.mean(axis=1).rolling(n).var()
    sd = rets.rolling(n).std()
    s_var = (sd ** 2).sum(axis=1, min_count=k)
    s_sd = sd.sum(axis=1, min_count=k)
    rho = (k * k * var_p - s_var) / (s_sd ** 2 - s_var)
    return rho.clip(-1, 1)


@family
def correlation_regime(d, members=tuple(SECTORS), risk_on="SPY", risk_off="IEF", n=21, lookback=252, q=0.8,
                       trend=0, freq="D"):
    """Hold `risk_on` unless the sector ETFs move in lockstep. When the n-day average pairwise correlation
    of the members is above its own q-quantile over the last `lookback` days (diversification breaking down,
    which Pollet & Wilson 2010 show precedes weak/volatile markets), switch to `risk_off` ("cash" = flat).
    trend > 0: only go risk-off when risk_on is also below its trend-day average."""
    mem = [m for m in members if m in d.close.columns]
    rho = implied_avg_corr(d.close[mem].pct_change(), n)
    hi = rho > rho.rolling(lookback, min_periods=max(n, lookback // 2)).quantile(q)
    if trend:
        hi &= d.close[risk_on] < _sma(d.close[risk_on], trend)
    ok = rho.notna()
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = np.where(ok & ~hi, 1.0, 0.0)
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok & hi, 1.0, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_correlation_regime(rng: random.Random) -> dict:
    on, off = rng.choice(RISK_ON), rng.choice(RISK_OFF)
    params = {"members": SECTORS, "risk_on": on, "risk_off": off, "n": rng.choice([10, 15, 21, 30, 42, 63]),
              "lookback": rng.choice([126, 252, 504, 756]), "q": rng.choice([0.6, 0.7, 0.75, 0.8, 0.85, 0.9]),
              "trend": rng.choice([0, 0, 100, 150, 200]), "freq": rng.choice(["D", "W"])}
    overlays = ["vol_target"] if rng.random() < 0.25 else []
    return _idea("correlation_regime", SECTORS, on, off, params, overlays)


NEW_CATEGORIES["correlation_regime"] = {
    "families": ["correlation_regime"], "sprint": 1, "added": "2026-12-09",
    "summary": "Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high "
               "versus its own history), back in when they decouple.",
    "why": "high average correlation means diversification is breaking down and predicts weak, volatile markets",
    "source": "Pollet & Wilson, 'Average correlation and stock market returns' (J. Financial Economics 2010)",
    "url": "https://doi.org/10.1016/j.jfineco.2009.12.004"}
SAMPLERS["correlation_regime"] = _sample_correlation_regime


# ---------------------------------------------------------------- sprint 2 (2026-12-09): psychological anchors

def _nearness(c: pd.Series | pd.DataFrame, n: int | str) -> pd.Series | pd.DataFrame:
    """Close divided by its highest close over the last n days ("all" = every day so far). 1.0 = at the high."""
    hi = c.cummax() if n == "all" else c.rolling(int(n), min_periods=int(n)).max()
    return c / hi


@family
def anchor_52w(d, anchor="SPY", risk_on="SPY", risk_off="IEF", window=252, hist="all", beta=0.0, mode="level",
               thr=0.95, lookback=504, q=0.5, freq="D"):
    """Li & Yu (2012) psychological anchors. x52 = anchor close / its 52-week (window) high, xmax = close / its
    historical (`hist`) high. Investors under-react near the 52-week high (good news gets priced slowly, so
    nearness predicts HIGHER returns), but the historical high marks overreaction (nearness predicts lower).
    score = x52 - beta * xmax. mode "level": hold risk_on while score >= thr - beta (beta shifts the line by the
    usual xmax ~ 1). mode "rank": hold risk_on while score is above its own q-quantile over `lookback` days.
    Otherwise hold risk_off ("cash" = flat)."""
    c = d.close[anchor]
    score = _nearness(c, window) - beta * _nearness(c, hist)
    if mode == "rank":
        on = score >= score.rolling(lookback, min_periods=lookback // 2).quantile(q)
    else:
        on = score >= thr - beta
    ok = score.notna()
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = np.where(ok & on, 1.0, 0.0)
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok & ~on, 1.0, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


ANCHORS = ["SPY", "DIA", "QQQ", "IWM"]


def _sample_anchor_52w(rng: random.Random) -> dict:
    anchor, on, off = rng.choice(ANCHORS), rng.choice(RISK_ON), rng.choice(RISK_OFF)
    mode = rng.choice(["level", "level", "rank"])
    params = {"anchor": anchor, "risk_on": on, "risk_off": off, "window": rng.choice([126, 189, 252, 378]),
              "hist": rng.choice(["all", 756, 1260]), "beta": rng.choice([0.0, 0.0, 0.25, 0.5, 0.75, 1.0]),
              "mode": mode, "freq": rng.choice(["D", "W"])}
    if mode == "level":
        params["thr"] = rng.choice([0.85, 0.88, 0.9, 0.92, 0.94, 0.95, 0.96, 0.97, 0.98])
    else:
        params.update(lookback=rng.choice([252, 504, 756]), q=rng.choice([0.2, 0.3, 0.4, 0.5]))
    overlays = ["vol_target"] if rng.random() < 0.25 else []
    return _idea("anchor_52w", [anchor], on, off, params, overlays)


NEW_CATEGORIES["psychological_anchors"] = {
    "families": ["anchor_52w"], "sprint": 2, "added": "2026-12-09",
    "summary": "Market timing on the index's distance from its 52-week high: stay in stocks while the index sits "
               "near its 52-week high (discounted for nearness to its all-time high), step aside when it falls away.",
    "why": "investors anchor on the 52-week high and under-react to good news near it, so nearness to the 52-week "
           "high predicts higher returns (nearness to the all-time high predicts lower ones)",
    "source": "Li & Yu, 'Investor attention, psychological anchors, and stock return predictability' (J. Financial "
              "Economics 2012)",
    "url": "https://doi.org/10.1016/j.jfineco.2011.12.001"}
SAMPLERS["anchor_52w"] = _sample_anchor_52w


# ---------------------------------------------------------------- sprint 3 (2026-12-09): serial-correlation regime

def serial_dependence(r: pd.Series, n: int, stat: str = "vr", k: int = 5) -> pd.Series:
    """How trending (> 0) or mean-reverting (< 0) the last n daily returns were.
    stat "vr": Lo-MacKinlay variance ratio minus 1, VR(k) = var(k-day sums) / (k * var(1-day)), both over the
    trailing n days. stat "ac1": lag-1 autocorrelation over the trailing n days. Uses returns up to t only."""
    if stat == "ac1":
        return r.rolling(n, min_periods=n).corr(r.shift(1))
    rk = r.rolling(k, min_periods=k).sum()
    v1 = r.rolling(n, min_periods=n).var()
    vk = rk.rolling(n, min_periods=n).var()
    return vk / (k * v1) - 1.0


@family
def autocorr_switch(d, anchor="SPY", risk_on="SPY", risk_off="IEF", stat="vr", n=126, k=5, band=0.0,
                    trend_n=100, rev_n=5, neutral="trend", freq="D"):
    """Adaptive-markets switch between trend following and dip buying. Measure how the anchor index's returns
    have been behaving lately (variance ratio or lag-1 autocorrelation, `serial_dependence`). Trending regime
    (dependence > band): hold risk_on while the anchor is above its trend_n-day average. Mean-reverting regime
    (dependence < -band): hold risk_on after a down move (anchor's rev_n-day return < 0), step aside after an up
    move. In between: neutral "trend" uses the trend signal, "on" just holds risk_on. Otherwise risk_off
    ("cash" = flat)."""
    c = d.close[anchor]
    r = np.log(c).diff()
    dep = serial_dependence(r, int(n), stat, int(k))
    trend_on = c > _sma(c, int(trend_n))
    dip_on = c.pct_change(int(rev_n)) < 0
    neutral_on = trend_on if neutral == "trend" else pd.Series(True, index=c.index)
    on = np.where(dep > band, trend_on, np.where(dep < -band, dip_on, neutral_on))
    ok = (dep.notna() & _sma(c, int(trend_n)).notna()).to_numpy()
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = np.where(ok & on, 1.0, 0.0)
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok & ~on, 1.0, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_autocorr_switch(rng: random.Random) -> dict:
    anchor, on, off = rng.choice(ANCHORS), rng.choice(RISK_ON), rng.choice(RISK_OFF)
    stat = rng.choice(["vr", "vr", "ac1"])
    params = {"anchor": anchor, "risk_on": on, "risk_off": off, "stat": stat,
              "n": rng.choice([42, 63, 126, 252, 504]),
              "band": rng.choice([0.0, 0.02, 0.05, 0.1, 0.15] if stat == "vr" else [0.0, 0.02, 0.05, 0.08]),
              "trend_n": rng.choice([20, 50, 100, 150, 200]), "rev_n": rng.choice([1, 2, 3, 5, 10]),
              "neutral": rng.choice(["trend", "on"]), "freq": rng.choice(["D", "D", "W"])}
    if stat == "vr":
        params["k"] = rng.choice([2, 5, 10, 21])
    overlays = ["vol_target"] if rng.random() < 0.25 else []
    return _idea("autocorr_switch", [anchor], on, off, params, overlays)


NEW_CATEGORIES["serial_correlation_regime"] = {
    "families": ["autocorr_switch"], "sprint": 3, "added": "2026-12-09",
    "summary": "Measure whether the index has lately been trending or snapping back (variance ratio / "
               "autocorrelation of its daily returns) and switch rules to match: follow the trend in trending "
               "spells, buy dips in mean-reverting spells.",
    "why": "return predictability comes and goes (adaptive markets): the sign and size of serial correlation in US "
           "stocks shift with market conditions, so one fixed rule (trend or reversal) is wrong half the time",
    "source": "Kim, Shamsuddin & Lim, 'Stock return predictability and the adaptive markets hypothesis: evidence "
              "from century-long U.S. data' (J. Empirical Finance 2011); Lo & MacKinlay (1988) variance ratio",
    "url": "https://ideas.repec.org/a/eee/empfin/v18y2011i5p868-879.html"}
SAMPLERS["autocorr_switch"] = _sample_autocorr_switch


# ---------------------------------------------------------------- sprint 4 (2026-12-09): dispersion-gated rotation

def sector_dispersion(rets: pd.DataFrame, n: int) -> pd.Series:
    """Cross-sectional return dispersion: each day's standard deviation of the members' returns across the
    members, averaged over the last n days. Uses returns up to t only."""
    return rets.std(axis=1, ddof=0).where(rets.notna().all(axis=1)).rolling(n, min_periods=n).mean()


@family
def dispersion_rotation(d, members=tuple(SECTORS), risk_on="SPY", risk_off="IEF", disp_n=21, lookback=504,
                        q=0.5, mom_n=126, skip=0, top_k=3, high_mode="index", rev_n=252, freq="M"):
    """Sector momentum only when it tends to work. When sector return dispersion (`sector_dispersion`, n-day
    average) is at or below its own q-quantile over the last `lookback` days, hold the top_k members by
    mom_n-day return (skipping the last `skip` days), equal weight. When dispersion is high, momentum crashes
    and reversals are more likely, so high_mode decides: "index" holds risk_on, "reversal" holds the bottom
    top_k members by rev_n-day return, "off" holds risk_off ("cash" = flat)."""
    mem = [m for m in members if m in d.close.columns]
    c = d.close[mem]
    disp = sector_dispersion(c.pct_change(), int(disp_n))
    thr = disp.rolling(int(lookback), min_periods=int(lookback) // 2).quantile(q)
    low = (disp <= thr).to_numpy()
    ok = (disp.notna() & thr.notna()).to_numpy()
    mom = c.shift(int(skip)).pct_change(int(mom_n))
    k = max(1, min(int(top_k), len(mem)))
    pick_mom = _top_k(mom, k).astype(float) / k
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    use_mom = ok & low & (pick_mom.sum(axis=1) > 0.99).to_numpy()
    w[mem] = pick_mom.where(pd.Series(use_mom, index=c.index), 0.0, axis=0)
    hi = ok & ~low
    if high_mode == "reversal":
        pick_rev = _top_k(c.pct_change(int(rev_n)), k, ascending=True).astype(float) / k
        full = (pick_rev.sum(axis=1) > 0.99).to_numpy()
        w[mem] = w[mem] + pick_rev.where(pd.Series(hi & full, index=c.index), 0.0, axis=0)
    elif high_mode == "index":
        w[risk_on] = w[risk_on] + np.where(hi, 1.0, 0.0)
    elif risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = w[risk_off] + np.where(hi, 1.0, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_dispersion_rotation(rng: random.Random) -> dict:
    mode = rng.choice(["index", "reversal", "off"])
    on, off = rng.choice(RISK_ON), rng.choice(RISK_OFF)
    params = {"members": SECTORS, "risk_on": on, "risk_off": off,
              "disp_n": rng.choice([5, 10, 21, 42, 63]), "lookback": rng.choice([252, 504, 756, 1260]),
              "q": rng.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8]), "mom_n": rng.choice([21, 63, 126, 189, 252]),
              "skip": rng.choice([0, 0, 5, 21]), "top_k": rng.choice([1, 2, 3, 4]), "high_mode": mode,
              "rev_n": rng.choice([126, 252, 504]), "freq": rng.choice(["W", "M", "M"])}
    trade = list(SECTORS)
    if mode == "index":
        trade.append(on)
    elif mode == "off" and off != "cash":
        trade.append(off)
    trade = list(dict.fromkeys(trade))
    overlays = ["vol_target"] if rng.random() < 0.25 else []
    syms = list(dict.fromkeys(SECTORS + trade + ["SPY"]))
    return {"family": "dispersion_rotation", "symbols": syms, "trade_symbols": trade, "params": params,
            "overlays": overlays}


NEW_CATEGORIES["dispersion_gated_rotation"] = {
    "families": ["dispersion_rotation"], "sprint": 4, "added": "2026-12-09",
    "summary": "Rotate into the strongest sectors only when sector returns are bunched together (low cross-"
               "sectional dispersion); when dispersion is high, hold the index, buy the laggards, or step aside.",
    "why": "momentum pays when dispersion is low and tends to crash or reverse when dispersion spikes, so "
           "gating sector momentum by dispersion should keep its gains and skip its worst spells",
    "source": "Stivers & Sun, 'Cross-sectional return dispersion and time variation in value and momentum "
              "premiums' (J. Financial and Quantitative Analysis 2010)",
    "url": "https://doi.org/10.1017/S0022109010000384"}
SAMPLERS["dispersion_rotation"] = _sample_dispersion_rotation


# ---------------------------------------------------------------- sprint 5 (2026-12-09): market illiquidity

def amihud_illiquidity(close: pd.Series, volume: pd.Series, n: int) -> pd.Series:
    """Amihud (2002) illiquidity: average over the last n days of |daily return| / dollar volume (scaled by 1e9).
    High = each dollar traded moves the price a lot (thin, stressed market). Uses data up to t only."""
    dv = (close * volume).where(volume > 0)
    ratio = close.pct_change().abs() / dv * 1e9
    return ratio.rolling(int(n), min_periods=int(n)).mean()


@family
def amihud_regime(d, gauge="SPY", risk_on="SPY", risk_off="IEF", n=21, lookback=252, q=0.8, mode="avoid",
                  fast=5, trend=0, freq="D"):
    """Time the market on its own liquidity. illiq = n-day Amihud illiquidity of `gauge`; a liquidity shock is
    illiq above its own q-quantile over the last `lookback` days. mode "avoid": hold risk_on unless there is a
    shock, then risk_off ("cash" = flat). mode "rebound": also step back into risk_on during a shock once
    liquidity starts to recover (the `fast`-day illiquidity drops below the n-day one), because Amihud finds
    unexpected illiquidity lowers prices now and raises expected returns afterwards.
    trend > 0: only go risk-off when the gauge is also below its trend-day average."""
    c, v = d.close[gauge], d.volume[gauge]
    il = amihud_illiquidity(c, v, n)
    thr = il.rolling(int(lookback), min_periods=int(lookback) // 2).quantile(q)
    shock = il > thr
    if mode == "rebound":
        shock &= ~(amihud_illiquidity(c, v, fast) < il)
    if trend:
        shock &= c < _sma(c, int(trend))
    ok = il.notna() & thr.notna()
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = np.where(ok & ~shock, 1.0, 0.0)
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok & shock, 1.0, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


GAUGES = ["SPY", "QQQ", "IWM", "DIA"]


def _sample_amihud_regime(rng: random.Random) -> dict:
    gauge, on, off = rng.choice(GAUGES), rng.choice(RISK_ON), rng.choice(RISK_OFF)
    mode = rng.choice(["avoid", "rebound"])
    params = {"gauge": gauge, "risk_on": on, "risk_off": off, "n": rng.choice([5, 10, 21, 42, 63]),
              "lookback": rng.choice([126, 252, 504, 756]), "q": rng.choice([0.6, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95]),
              "mode": mode, "trend": rng.choice([0, 0, 50, 100, 200]), "freq": rng.choice(["D", "W"])}
    if mode == "rebound":
        params["fast"] = rng.choice([2, 3, 5])
    overlays = ["vol_target"] if rng.random() < 0.25 else []
    return _idea("amihud_regime", [gauge], on, off, params, overlays)


NEW_CATEGORIES["market_illiquidity"] = {
    "families": ["amihud_regime"], "sprint": 5, "added": "2026-12-09",
    "summary": "Step out of stocks when the market turns illiquid (Amihud illiquidity of the index ETF, price move "
               "per dollar traded, high versus its own history), optionally back in once liquidity starts to recover.",
    "why": "liquidity dries up in stress: unexpected rises in market illiquidity go with falling prices now and "
           "higher expected returns later, so avoiding the shock and buying its recovery should cut drawdowns",
    "source": "Amihud, 'Illiquidity and stock returns: cross-section and time-series effects' "
              "(J. Financial Markets 2002)",
    "url": "https://doi.org/10.1016/S1386-4181(01)00024-6"}
SAMPLERS["amihud_regime"] = _sample_amihud_regime


# ---------------------------------------------------------------- sprint 6 (2026-12-09): volume-return dynamics

def abnormal_volume(volume: pd.Series, k: int, n: int) -> pd.Series:
    """Volume of the last k days relative to the n days before them (1 = normal, 2 = twice the usual).
    The baseline window ends k days back, so the recent burst does not dilute its own yardstick."""
    v = volume.where(volume > 0)
    recent = v.rolling(int(k), min_periods=int(k)).mean()
    base = v.shift(int(k)).rolling(int(n), min_periods=int(n) // 2).mean()
    return recent / base


@family
def volume_reversal(d, gauge="SPY", risk_on="SPY", risk_off="IEF", k=1, vol_n=50, hi=1.5, lo=0.9, move=0.0,
                    mode="dip", hold=5, trend=0, freq="D"):
    """Read the market's k-day move together with the volume behind it (Campbell-Grossman-Wang 1993,
    Llorente-Michaely-Saar-Wang 2002): a drop on unusually HIGH volume is mostly forced/liquidity selling and
    tends to reverse; a drop on LOW volume is mostly information and tends to continue.
    r = k-day return of `gauge`, av = abnormal_volume(k, vol_n).
    mode "dip": flat/risk_off by default; hold risk_on for `hold` days after a high-volume drop
                (r < -move and av > hi). trend > 0: only when the gauge is above its trend-day average.
    mode "filter": hold risk_on by default; step to risk_off for `hold` days after a low-volume drop
                (r < -move and av < lo, information selling) or a high-volume spike up (av > hi and r > move,
                liquidity buying that reverses). trend > 0: only step out when the gauge is below its trend."""
    c = d.close[gauge]
    r = c / c.shift(int(k)) - 1
    av = abnormal_volume(d.volume[gauge], k, vol_n)
    ok = r.notna() & av.notna()
    up_trend = (c > _sma(c, int(trend))) if trend else pd.Series(True, index=c.index)
    if mode == "dip":
        event = ok & (r < -move) & (av > hi) & up_trend
    else:
        event = ok & (((r < -move) & (av < lo)) | ((r > move) & (av > hi))) & (~up_trend if trend else True)
    recent = event.astype(float).rolling(int(hold), min_periods=1).max() > 0
    on = recent if mode == "dip" else (ok & ~recent)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = np.where(on, 1.0, 0.0)
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok & ~on, 1.0, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_volume_reversal(rng: random.Random) -> dict:
    gauge, on, off = rng.choice(GAUGES), rng.choice(RISK_ON), rng.choice(RISK_OFF)
    mode = rng.choice(["dip", "filter"])
    params = {"gauge": gauge, "risk_on": on, "risk_off": off, "k": rng.choice([1, 2, 3, 5, 10]),
              "vol_n": rng.choice([20, 50, 100, 200]), "hi": rng.choice([1.2, 1.3, 1.5, 1.75, 2.0]),
              "lo": rng.choice([0.7, 0.8, 0.9, 1.0]), "move": rng.choice([0.0, 0.005, 0.01, 0.02]),
              "mode": mode, "hold": rng.choice([1, 2, 3, 5, 10, 21]), "trend": rng.choice([0, 0, 50, 100, 200]),
              "freq": rng.choice(["D", "D", "W"])}
    overlays = ["vol_target"] if rng.random() < 0.25 else []
    return _idea("volume_reversal", [gauge], on, off, params, overlays)


NEW_CATEGORIES["volume_return_dynamics"] = {
    "families": ["volume_reversal"], "sprint": 6, "added": "2026-12-09",
    "summary": "Judge each market move by the volume behind it: buy index drops that come on unusually heavy "
               "volume (forced selling) and step aside after quiet, low-volume drops (informed selling).",
    "why": "high-volume moves are mostly liquidity trades that market makers are paid to absorb, so they reverse; "
           "low-volume moves carry information and continue, so the same drop means opposite things",
    "source": "Campbell, Grossman & Wang, 'Trading volume and serial correlation in stock returns' (QJE 1993); "
              "Llorente, Michaely, Saar & Wang (RFS 2002)",
    "url": "https://doi.org/10.2307/2118454"}
SAMPLERS["volume_reversal"] = _sample_volume_reversal


# ---------------------------------------------------------------- sprint 7 (2026-12-09): good vs bad volatility

def semivariances(r: pd.Series, n: int) -> tuple[pd.Series, pd.Series]:
    """Realized downside and upside semivariance of daily returns over the last n days (Barndorff-Nielsen,
    Kinnebrock & Shephard 2010): RS- = sum of squared negative returns, RS+ = sum of squared positive ones."""
    n = int(n)
    neg = (r.clip(upper=0) ** 2).rolling(n, min_periods=n).sum()
    pos = (r.clip(lower=0) ** 2).rolling(n, min_periods=n).sum()
    return neg, pos


@family
def semivariance_regime(d, gauge="SPY", risk_on="SPY", risk_off="IEF", n=21, lookback=252, q=0.8,
                        mode="switch", target=0.15, trend=0, freq="D"):
    """Split the gauge's recent volatility into 'bad' (down-day) and 'good' (up-day) parts. Patton & Sheppard
    (2015) show bad volatility drives future volatility far more than good volatility, so the mix tells us
    whether turbulence is building. bad = RS- / (RS- + RS+) over n days.
    mode "switch": hold risk_on; step to risk_off while `bad` is above its own q-quantile over `lookback` days
                   (trend > 0: only when the gauge is also below its trend-day average).
    mode "good_out": the mirror test (Bollerslev, Li & Zhao 2020: high good volatility -> lower future returns):
                   step out while `bad` is below its (1-q)-quantile.
    mode "scale": weight in risk_on = min(1, target / bad-vol forecast), where the forecast is the annualised
                   vol implied by the downside semivariance alone (sqrt(2 * RS- * 252 / n)); the rest goes to
                   risk_off. trend > 0: flat risk_on below the trend."""
    c = d.close[gauge]
    r = c.pct_change()
    neg, pos = semivariances(r, n)
    tot = neg + pos
    bad = (neg / tot).where(tot > 0)
    ok = bad.notna()
    minp = max(int(n), int(lookback) // 2)
    down = (c < _sma(c, int(trend))) if trend else pd.Series(True, index=c.index)
    if mode == "scale":
        vol = np.sqrt(2.0 * neg * 252.0 / int(n))
        on = (target / vol.where(vol > 0)).clip(upper=1.0).fillna(1.0).where(ok, 0.0)
        if trend:
            on = on.where(~down, 0.0)
    else:
        if mode == "switch":
            out = bad > bad.rolling(int(lookback), min_periods=minp).quantile(q)
        else:
            out = bad < bad.rolling(int(lookback), min_periods=minp).quantile(1 - q)
        if trend:
            out &= down
        on = (ok & ~out).astype(float)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_semivariance_regime(rng: random.Random) -> dict:
    gauge, on, off = rng.choice(GAUGES), rng.choice(RISK_ON), rng.choice(RISK_OFF)
    params = {"gauge": gauge, "risk_on": on, "risk_off": off, "n": rng.choice([5, 10, 15, 21, 42, 63]),
              "lookback": rng.choice([126, 252, 504, 756]), "q": rng.choice([0.6, 0.7, 0.75, 0.8, 0.85, 0.9]),
              "mode": rng.choice(["switch", "switch", "scale", "good_out"]),
              "target": rng.choice([0.10, 0.12, 0.15, 0.20]), "trend": rng.choice([0, 0, 50, 100, 200]),
              "freq": rng.choice(["D", "D", "W"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("semivariance_regime", [gauge], on, off, params, overlays)


NEW_CATEGORIES["volatility_asymmetry"] = {
    "families": ["semivariance_regime"], "sprint": 7, "added": "2026-12-09",
    "summary": "Split recent market volatility into down-day ('bad') and up-day ('good') parts and step out of, or "
               "scale down, stocks when the bad part dominates, since that is the part that predicts more turbulence.",
    "why": "bad (downside) volatility is far more persistent and predictive of future volatility than good "
           "volatility, so reacting to its share should dodge drawdowns earlier than total-volatility rules",
    "source": "Patton & Sheppard, 'Good volatility, bad volatility: signed jumps and the persistence of "
              "volatility' (Review of Economics and Statistics 2015); Bollerslev, Li & Zhao (JFQA 2020)",
    "url": "https://doi.org/10.1162/REST_a_00503"}
SAMPLERS["semivariance_regime"] = _sample_semivariance_regime


# ---------------------------------------------------------------- sprint 8 (2026-12-09): momentum turning points

CYCLE_STATES = ("bull", "correction", "bear", "rebound")


def cycle_state(c: pd.Series, slow: int, fast: int) -> pd.Series:
    """Market cycle state from the signs of a slow and a fast trailing return (Goulding, Harvey & Mazzoleni 2023):
    0 bull (slow up, fast up), 1 correction (slow up, fast down), 2 bear (both down), 3 rebound (slow down, fast up).
    NaN until both returns exist. Uses closes up to t only."""
    s, f = c / c.shift(int(slow)) - 1, c / c.shift(int(fast)) - 1
    st = pd.Series(np.select([(s >= 0) & (f >= 0), (s >= 0) & (f < 0), (s < 0) & (f < 0)], [0, 1, 2], 3),
                   index=c.index, dtype=float)
    return st.where(s.notna() & f.notna())


def state_stats(st: pd.Series, r: pd.Series, window: int = 0, min_obs: int = 60) -> pd.DataFrame:
    """For each state k and day t: mean and std of the gauge's next-day return after past days in state k, using
    only pairs (state at s-1, return at s) with s <= t. window 0 = expanding, else the last `window` pairs."""
    prev = st.shift(1)
    out = {}
    for k in range(4):
        hit = (prev == k) & r.notna()
        x = r.where(hit, 0.0)
        one = hit.astype(float)
        if window:
            n, s1, s2 = (one.rolling(window, min_periods=1).sum(), x.rolling(window, min_periods=1).sum(),
                         (x * x).rolling(window, min_periods=1).sum())
        else:
            n, s1, s2 = one.cumsum(), x.cumsum(), (x * x).cumsum()
        mu = (s1 / n).where(n >= min_obs)
        sd = np.sqrt((s2 / n - mu ** 2).clip(lower=0)).where(n >= min_obs)
        out[(k, "mu")], out[(k, "sd")] = mu, sd
    return pd.DataFrame(out)


@family
def cycle_state_momentum(d, gauge="SPY", risk_on="SPY", risk_off="IEF", slow=252, fast=21, mode="fixed",
                         correction=0.5, rebound=0.5, bear=0.0, window=0, min_obs=60, freq="D"):
    """Trend rules are slow at turning points: after a crash a 12-month signal stays short through the rebound, and
    at a top it stays long through the correction. Goulding, Harvey & Mazzoleni (JFE 2023) split time into four
    states by the signs of a slow and a fast trailing return and pick how much to hold in each.
    mode "fixed": hold 1 in bull, `correction` / `bear` / `rebound` of risk_on in the other states (the paper's
                  static intermediate speeds).
    mode "learned": hold risk_on in a state only while the gauge's average next-day return after that state has
                  been positive so far (the paper's dynamic speed selection, estimated from past data only).
    mode "sharpe": like learned, but weight = the state's past annualised Sharpe (mean/std of those next-day
                  returns * sqrt(252)) clipped to 0..1: full weight at a state Sharpe >= 1, nothing at <= 0.
    The rest of the weight goes to risk_off."""
    c = d.close[gauge]
    st = cycle_state(c, slow, fast)
    ok = st.notna()
    if mode == "fixed":
        table = {0: 1.0, 1: float(correction), 2: float(bear), 3: float(rebound)}
        on = st.map(table)
    else:
        stats = state_stats(st, c.pct_change(), int(window), int(min_obs))
        on = pd.Series(np.nan, index=c.index)
        for k in range(4):
            mu, sd = stats[(k, "mu")], stats[(k, "sd")]
            if mode == "learned":
                v = (mu > 0).astype(float).where(mu.notna())
            else:
                v = (mu / sd.where(sd > 0) * np.sqrt(252.0)).clip(0, 1)
            # before a state has min_obs past days, fall back to the paper's static weights
            v = v.fillna({0: 1.0, 1: float(correction), 2: float(bear), 3: float(rebound)}[k])
            on = on.where(st != k, v)
    on = on.where(ok, 0.0).fillna(0.0).clip(0, 1)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_cycle_state_momentum(rng: random.Random) -> dict:
    gauge, on, off = rng.choice(GAUGES), rng.choice(RISK_ON), rng.choice(RISK_OFF)
    params = {"gauge": gauge, "risk_on": on, "risk_off": off, "slow": rng.choice([126, 189, 252, 378]),
              "fast": rng.choice([5, 10, 21, 42, 63]), "mode": rng.choice(["fixed", "learned", "sharpe"]),
              "correction": rng.choice([0.0, 0.25, 0.5, 0.75, 1.0]), "rebound": rng.choice([0.0, 0.25, 0.5, 0.75, 1.0]),
              "bear": rng.choice([0.0, 0.0, 0.25]), "window": rng.choice([0, 0, 756, 1260]),
              "min_obs": rng.choice([40, 60, 120]), "freq": rng.choice(["D", "D", "W"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("cycle_state_momentum", [gauge], on, off, params, overlays)


NEW_CATEGORIES["momentum_turning_points"] = {
    "families": ["cycle_state_momentum"], "sprint": 8, "added": "2026-12-09",
    "summary": "Split the market into bull / correction / bear / rebound states from a slow and a fast trend signal, "
               "and pick how much stock to hold in each state (fixed in-between amounts, or learned from past data).",
    "why": "plain trend rules lose most at turning points (late out at tops, late back in after crashes); "
           "treating corrections and rebounds as their own states cut that loss and raised Sharpe out of sample",
    "source": "Goulding, Harvey & Mazzoleni, 'Momentum turning points' (Journal of Financial Economics 149(3), 2023); "
              "Garg, Goulding, Harvey & Mazzoleni, 'Breaking bad trends' (Financial Analysts Journal 2021)",
    "url": "https://econpapers.repec.org/RePEc:eee:jfinec:v:149:y:2023:i:3:p:378-406"}
SAMPLERS["cycle_state_momentum"] = _sample_cycle_state_momentum


# ---------------------------------------------------------------- sprint 9 (2026-12-09): uncertainty about risk

def vol_of_vol(r: pd.Series, vol_n: int, vv_n: int, kind: str = "cv") -> tuple[pd.Series, pd.Series]:
    """Realized volatility of volatility of daily returns r. vol = vol_n-day standard deviation of r
    (annualised). kind "cv": standard deviation of vol over the last vv_n days divided by its mean there (how
    unstable risk has been, relative to its level); kind "dlog": standard deviation of the daily changes in
    log(vol) over the last vv_n days. Returns (vol, volvol). Uses returns up to t only."""
    vol = r.rolling(int(vol_n), min_periods=int(vol_n)).std() * np.sqrt(252.0)
    if kind == "dlog":
        vv = np.log(vol.where(vol > 0)).diff().rolling(int(vv_n), min_periods=int(vv_n)).std()
    else:
        m = vol.rolling(int(vv_n), min_periods=int(vv_n)).mean()
        vv = vol.rolling(int(vv_n), min_periods=int(vv_n)).std() / m.where(m > 0)
    return vol, vv


@family
def vol_of_vol_regime(d, gauge="SPY", risk_on="SPY", risk_off="IEF", vol_n=10, vv_n=63, kind="cv",
                      lookback=504, q=0.8, mode="switch", target=1.0, trend=0, freq="D"):
    """Time the market on uncertainty about risk itself. vv = realized volatility of the gauge's volatility
    (`vol_of_vol`). Baltussen, van Bekkum & van der Grient (2018) and Huang, Schlag, Shaliastovich & Thimme
    (2019) find that high vol-of-vol goes with lower future stock returns, separately from the level of vol.
    mode "switch": hold risk_on; step to risk_off while vv is above its own q-quantile over `lookback` days.
    mode "rising": step out only while vv is high AND vol is rising (vol above its vv_n-day average), so calm
                   but jumpy markets stay invested.
    mode "scale":  weight in risk_on = min(1, target * median(vv over lookback) / vv): less stock the more
                   unstable risk is than usual; the rest goes to risk_off.
    trend > 0: only step out (or scale down) while the gauge is below its trend-day average."""
    c = d.close[gauge]
    vol, vv = vol_of_vol(c.pct_change(), int(vol_n), int(vv_n), kind)
    minp = max(int(vv_n), int(lookback) // 2)
    ok = vv.notna()
    down = (c < _sma(c, int(trend))) if trend else pd.Series(True, index=c.index)
    if mode == "scale":
        med = vv.rolling(int(lookback), min_periods=minp).median()
        on = (float(target) * med / vv.where(vv > 0)).clip(0, 1)
        ok &= med.notna()
        on = on.where(ok, 0.0).fillna(1.0)
        if trend:
            on = on.where(down, 1.0).where(ok, 0.0)
    else:
        thr = vv.rolling(int(lookback), min_periods=minp).quantile(q)
        ok &= thr.notna()
        out = vv > thr
        if mode == "rising":
            out &= vol > vol.rolling(int(vv_n), min_periods=int(vv_n)).mean()
        if trend:
            out &= down
        on = (ok & ~out).astype(float)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_vol_of_vol_regime(rng: random.Random) -> dict:
    gauge, on, off = rng.choice(GAUGES), rng.choice(RISK_ON), rng.choice(RISK_OFF)
    params = {"gauge": gauge, "risk_on": on, "risk_off": off, "vol_n": rng.choice([5, 10, 21]),
              "vv_n": rng.choice([21, 42, 63, 126]), "kind": rng.choice(["cv", "dlog"]),
              "lookback": rng.choice([252, 504, 756, 1260]), "q": rng.choice([0.6, 0.7, 0.75, 0.8, 0.85, 0.9]),
              "mode": rng.choice(["switch", "rising", "scale"]), "target": rng.choice([0.75, 1.0, 1.25, 1.5]),
              "trend": rng.choice([0, 0, 50, 100, 200]), "freq": rng.choice(["D", "D", "W"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("vol_of_vol_regime", [gauge], on, off, params, overlays)


NEW_CATEGORIES["uncertainty_about_risk"] = {
    "families": ["vol_of_vol_regime"], "sprint": 9, "added": "2026-12-09",
    "summary": "Measure how unstable the market's volatility itself has been (volatility of volatility) and step "
               "out of, or scale down, stocks when that instability is unusually high for the period.",
    "why": "investors demand a premium for not knowing how risky stocks are; spikes in vol-of-vol come before "
           "lower returns and sharp sell-offs even when the level of volatility still looks normal",
    "source": "Baltussen, van Bekkum & van der Grient, 'Unknown unknowns: uncertainty about risk and stock returns' "
              "(JFQA 2018, cross-section; applied here to index timing); Huang, Schlag, Shaliastovich & Thimme, 'Volatility-of-volatility risk' (JFQA 2019)",
    "url": "https://ideas.repec.org/a/cup/jfinqa/v53y2018i04p1615-1651_00.html"}
SAMPLERS["vol_of_vol_regime"] = _sample_vol_of_vol_regime


# ---------------------------------------------------------------- sprint 10 (2026-12-10): risk appetite index

APPETITE_SETS = {
    "broad": ["SPY", "QQQ", "IWM", "EEM", "EFA", "HYG", "LQD", "IEF", "TLT", "SHY", "GLD"],
    "equity_bond": ["SPY", "QQQ", "IWM", "EEM", "HYG", "IEF", "TLT", "SHY"],
    "sectors_bonds": SECTORS + ["IEF", "TLT", "SHY"],
}


def risk_appetite(close: pd.DataFrame, ret_n: int, vol_n: int) -> pd.Series:
    """Kumar & Persaud risk-appetite index: each day, the rank (Spearman) correlation across assets between
    their return over the last ret_n days and their volatility measured BEFORE that window (vol_n days ending
    ret_n days ago). Near +1: the riskiest assets are doing best (appetite rising); near -1: money is running
    to the safest ones. Uses closes up to t only; NaN until every asset has history."""
    r = close.pct_change()
    ret = close / close.shift(int(ret_n)) - 1.0
    vol = r.rolling(int(vol_n), min_periods=int(vol_n)).std().shift(int(ret_n))
    full = ret.notna().all(axis=1) & vol.notna().all(axis=1)
    rr, rv = ret.rank(axis=1), vol.rank(axis=1)
    rr = rr.sub(rr.mean(axis=1), axis=0)
    rv = rv.sub(rv.mean(axis=1), axis=0)
    den = np.sqrt((rr ** 2).sum(axis=1) * (rv ** 2).sum(axis=1))
    rho = (rr * rv).sum(axis=1) / den.where(den > 0)
    return rho.where(full)


@family
def risk_appetite_regime(d, members=tuple(APPETITE_SETS["broad"]), risk_on="SPY", risk_off="IEF", ret_n=21,
                         vol_n=63, smooth=5, mode="level", thr=0.0, lookback=504, q=0.3, trend=0, freq="D"):
    """Time stocks on investors' cross-asset risk appetite (`risk_appetite`, smoothed over `smooth` days).
    mode "level":    hold risk_on while appetite > thr, else risk_off.
    mode "quantile": step to risk_off only while appetite is below its own q-quantile over `lookback` days.
    mode "scale":    weight in risk_on = (appetite + 1) / 2 (0 at full flight-to-safety, 1 at full appetite).
    trend > 0: only step out (or scale down) while risk_on is below its trend-day average."""
    mem = [m for m in members if m in d.close.columns]
    gi = risk_appetite(d.close[mem], int(ret_n), int(vol_n))
    if int(smooth) > 1:
        gi = gi.rolling(int(smooth), min_periods=int(smooth)).mean()
    ok = gi.notna()
    c = d.close[risk_on]
    down = (c < _sma(c, int(trend))) if trend else pd.Series(True, index=c.index)
    if mode == "scale":
        on = ((gi + 1.0) / 2.0).clip(0, 1)
        if trend:
            on = on.where(down, 1.0)
        on = on.where(ok, 0.0)
    else:
        if mode == "quantile":
            lim = gi.rolling(int(lookback), min_periods=int(lookback) // 2).quantile(float(q))
            ok &= lim.notna()
        else:
            lim = float(thr)
        out = (gi < lim) & down
        on = (ok & ~out).astype(float)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_risk_appetite_regime(rng: random.Random) -> dict:
    on, off = rng.choice(RISK_ON), rng.choice(RISK_OFF)
    members = APPETITE_SETS[rng.choice(list(APPETITE_SETS))]
    params = {"members": members, "risk_on": on, "risk_off": off, "ret_n": rng.choice([5, 10, 21, 42, 63]),
              "vol_n": rng.choice([21, 63, 126, 252]), "smooth": rng.choice([1, 5, 10, 21]),
              "mode": rng.choice(["level", "quantile", "scale"]),
              "thr": rng.choice([-0.3, -0.2, -0.1, 0.0, 0.1]), "lookback": rng.choice([252, 504, 756]),
              "q": rng.choice([0.1, 0.2, 0.3, 0.4]), "trend": rng.choice([0, 0, 50, 100, 200]),
              "freq": rng.choice(["D", "D", "W"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("risk_appetite_regime", list(members), on, off, params, overlays)


NEW_CATEGORIES["risk_appetite_index"] = {
    "families": ["risk_appetite_regime"], "sprint": 10, "added": "2026-12-10",
    "summary": "Each day rank a dozen stock, bond and gold ETFs by how risky they were and by how they did lately; "
               "hold stocks while the riskiest assets are winning (risk appetite) and step to bonds when money "
               "runs to the safest ones.",
    "why": "shifts in investors' appetite for risk move all assets at once in order of their riskiness, and a "
           "falling appetite index has come before stock sell-offs and contagion episodes",
    "source": "Kumar & Persaud, 'Pure contagion and investors' shifting risk appetite' (Int'l Finance 2002, IMF WP "
              "01/134); Misina, 'What does the risk-appetite index measure?' (Bank of Canada WP 2003-23)",
    "url": "https://www.imf.org/en/Publications/WP/Issues/2016/12/30/Pure-Contagion-and-Investors-Shifting-Risk-Appetite-Analytical-Issues-and-Empirical-Evidence-15198"}
SAMPLERS["risk_appetite_regime"] = _sample_risk_appetite_regime


# ---------------------------------------------------------------- sprint 11 (2026-12-10): overnight vs intraday tug of war

def night_day_returns(open_: pd.Series, close: pd.Series) -> tuple[pd.Series, pd.Series]:
    """Split each day's log return into its overnight part (previous close -> today's open) and its intraday
    part (today's open -> today's close). Both are known at today's close."""
    o = open_.where(open_ > 0)
    c = close.where(close > 0)
    return np.log(o / c.shift(1)), np.log(c / o)


@family
def tug_of_war_regime(d, gauge="SPY", risk_on="SPY", risk_off="IEF", n=21, mode="intraday", ma=50, thr=0.0,
                      trend=0, freq="D"):
    """Time stocks on who is pushing the market: overnight moves (news, retail orders at the open) versus
    intraday moves (institutions trading during the session), measured on `gauge` over the last n days.
    mode "intraday":   hold risk_on while the n-day intraday return is above thr (institutions buying).
    mode "divergence": step to risk_off only while overnight gains (> thr) are being sold intraday (< -thr).
    mode "smi":        smart money index = running sum of (intraday - overnight); hold risk_on while it is
                       above its own ma-day average (n smooths the daily flow first).
    trend > 0: only step out while risk_on is below its trend-day average."""
    night, day = night_day_returns(d.open[gauge], d.close[gauge])
    n = int(n)
    cn = night.rolling(n, min_periods=n).sum()
    cd = day.rolling(n, min_periods=n).sum()
    ok = cn.notna() & cd.notna()
    if mode == "smi":
        flow = (day - night).rolling(n, min_periods=n).mean().fillna(0.0)
        smi = flow.cumsum()
        avg = smi.rolling(int(ma), min_periods=int(ma)).mean()
        ok &= avg.notna() & (ok.cumsum() > int(ma))
        out = smi < avg
    elif mode == "divergence":
        out = (cn > float(thr)) & (cd < -float(thr))
    else:
        out = cd <= float(thr)
    c = d.close[risk_on]
    if trend:
        out &= c < _sma(c, int(trend))
    on = (ok & ~out).astype(float)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_tug_of_war_regime(rng: random.Random) -> dict:
    on, off = rng.choice(RISK_ON), rng.choice(RISK_OFF)
    gauge = rng.choice(["SPY", "QQQ", "IWM", "DIA"])
    params = {"gauge": gauge, "risk_on": on, "risk_off": off, "n": rng.choice([5, 10, 21, 42, 63]),
              "mode": rng.choice(["intraday", "divergence", "smi"]), "ma": rng.choice([10, 20, 50, 100, 200]),
              "thr": rng.choice([0.0, 0.005, 0.01, 0.02]), "trend": rng.choice([0, 0, 50, 100, 200]),
              "freq": rng.choice(["D", "D", "W"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("tug_of_war_regime", [gauge], on, off, params, overlays)


NEW_CATEGORIES["overnight_intraday_tug_of_war"] = {
    "families": ["tug_of_war_regime"], "sprint": 11, "added": "2026-12-10",
    "summary": "Split every day's market move into the overnight gap and the move during the session; hold stocks "
               "while the session (institutional) money is buying, and step to bonds when overnight gains keep "
               "getting sold during the day (a daily 'smart money index').",
    "why": "institutions do most of their trading during the session while news and retail orders land at the "
           "open, so intraday returns show the informed side's demand; overnight strength sold off intraday has "
           "marked distribution before declines",
    "source": "Lou, Polk & Skouras, 'A tug of war: Overnight versus intraday expected returns' (JFE 2019); "
              "Cliff, Cooper & Gulen, 'Return differences between trading and non-trading hours' (2008); "
              "Hays' Smart Money Index",
    "url": "https://doi.org/10.1016/j.jfineco.2019.03.011"}
SAMPLERS["tug_of_war_regime"] = _sample_tug_of_war_regime


# ---------------------------------------------------------------- sprint 12 (2026-12-10): macro momentum vote

# each macro gauge: (numerator, denominator or None, +1 if a rising value is good for stocks, -1 if bad)
MACRO_GAUGES = {
    "growth": (("XLI", "XLY"), ("XLU", "XLP"), 1),   # cyclicals beating defensives = growth improving
    "commodities": (("DBC",), None, 1),               # rising raw-material prices = demand picking up
    "rates": (("IEF",), None, 1),                     # rising Treasury prices = falling yields = easier money
    "credit": (("HYG",), ("IEF",), 1),                # junk beating Treasuries = lenders willing to take risk
    "inflation": (("TIP",), ("IEF",), 1),             # breakevens rising out of deflation scares
    "sentiment": (("SPY",), None, 1),                 # the stock market's own trend
}


def macro_votes(close: pd.DataFrame, gauges, n: int) -> pd.DataFrame:
    """+1 / -1 per macro gauge: the sign of its n-day change (log of an equal-weight basket, or of a ratio of
    two baskets), times the gauge's direction. NaN until the gauge has n days of history."""
    out = {}
    for g in gauges:
        num, den, sign = MACRO_GAUGES[g]
        if not all(s in close.columns for s in num + (den or ())):
            continue
        x = np.log(close[list(num)]).mean(axis=1)
        if den:
            x = x - np.log(close[list(den)]).mean(axis=1)
        ch = x - x.shift(int(n))
        out[g] = np.sign(ch).where(ch.notna()) * sign
    return pd.DataFrame(out, index=close.index)


@family
def macro_momentum_regime(d, gauges=("growth", "commodities", "rates", "credit", "sentiment"), risk_on="SPY",
                          risk_off="IEF", n=126, thr=0.0, mode="switch", trend=0, freq="W"):
    """Time stocks on the trend of the economy rather than of the stock itself: every gauge in `gauges`
    (cyclicals vs defensives, commodities, bond prices, credit, breakevens, the market) votes +1 or -1 by the
    sign of its n-day change. score = average vote in [-1, 1].
    mode "switch": hold risk_on while score > thr, else risk_off ("cash" = flat).
    mode "scale":  weight on risk_on = (score + 1) / 2, the rest in risk_off.
    trend > 0: only step out while risk_on is below its trend-day average."""
    v = macro_votes(d.close, gauges, n)
    ok = v.notna().all(axis=1) & (v.shape[1] > 0)
    score = v.mean(axis=1).where(ok)
    if mode == "scale":
        on = ((score + 1.0) / 2.0).clip(0, 1)
    else:
        on = (score > float(thr)).astype(float)
    c = d.close[risk_on]
    if trend:
        on = on.where(~(c >= _sma(c, int(trend))), 1.0)
    on = on.where(ok, 0.0).fillna(0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_macro_momentum_regime(rng: random.Random) -> dict:
    on, off = rng.choice(RISK_ON), rng.choice(RISK_OFF)
    names = list(MACRO_GAUGES)
    gauges = sorted(rng.sample(names, rng.choice([3, 3, 4, 4, 5, 6])), key=names.index)
    k = len(gauges)
    params = {"gauges": gauges, "risk_on": on, "risk_off": off, "n": rng.choice([21, 42, 63, 126, 189, 252]),
              "thr": rng.choice([round(-2 / k, 4), 0.0, round(1 / k, 4), round(2 / k, 4)]),
              "mode": rng.choice(["switch", "switch", "scale"]), "trend": rng.choice([0, 0, 100, 200]),
              "freq": rng.choice(["D", "W", "W", "M"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    members = []
    for g in gauges:
        num, den, _ = MACRO_GAUGES[g]
        members += list(num) + list(den or ())
    return _idea("macro_momentum_regime", members, on, off, params, overlays)


NEW_CATEGORIES["macro_momentum"] = {
    "families": ["macro_momentum_regime"], "sprint": 12, "added": "2026-12-10",
    "summary": "Let the economy's trends vote: cyclicals vs defensives, commodities, bond prices, credit, inflation "
               "expectations and the market each say up or down from their last few months; hold stocks while "
               "most votes are bullish and step to bonds or cash when they turn.",
    "why": "stock prices react slowly to trends in growth, monetary policy and risk appetite, so the direction "
           "those macro gauges have been moving predicts asset returns (macro momentum), and a vote across "
           "several independent gauges is steadier than any single signal",
    "source": "Brooks, 'A Half Century of Macro Momentum' (AQR 2017); Hong, Torous & Valkanov, 'Do industries "
              "lead stock markets?' (JFE 2007)",
    "url": "https://www.aqr.com/Insights/Research/White-Papers/A-Half-Century-of-Macro-Momentum"}
SAMPLERS["macro_momentum_regime"] = _sample_macro_momentum_regime


# ---------------------------------------------------------------- sprint 13 (2026-12-10): Dow Theory confirmation

def dow_state(c: pd.Series, n: int) -> pd.Series:
    """+1 after the last n-day closing high, -1 after the last n-day closing low (Hamilton's primary trend of
    one average); NaN until the first of either. Uses closes up to and including today only."""
    n = int(n)
    hi = c >= c.rolling(n, min_periods=n).max()
    lo = c <= c.rolling(n, min_periods=n).min()
    ev = pd.Series(np.nan, index=c.index)
    ev[hi] = 1.0
    ev[lo & ~hi] = -1.0
    return ev.ffill()


@family
def dow_theory_regime(d, industrials="DIA", transports="IYT", risk_on="SPY", risk_off="IEF", n=63,
                      mode="confirm", ma=200, trend=0, freq="D"):
    """Dow Theory: a market trend is real only when the industrials and the transports agree.
    Each average's primary trend is its last n-day closing extreme (+1 after a new high, -1 after a new low).
    mode "confirm":  bull market once both averages are at +1, bear once both are at -1, otherwise the last
                     confirmed trend carries on (Hamilton: a trend lasts until it is reversed by both averages).
    mode "either":   step out as soon as either average's trend is -1 (non-confirmation counts as a warning).
    mode "relative": hold risk_on while transports beat industrials (ratio above its ma-day average) or both
                     are above their own ma-day averages (goods are moving: the economy is shipping).
    trend > 0: only step out while risk_on is below its trend-day average."""
    ci, ct = d.close[industrials], d.close[transports]
    if mode == "relative":
        ma = int(ma)
        ratio = np.log(ct) - np.log(ci)
        rma = ratio.rolling(ma, min_periods=ma).mean()
        ai, at = _sma(ci, ma), _sma(ct, ma)
        ok = rma.notna() & ai.notna() & at.notna()
        on = ((ratio > rma) | ((ci > ai) & (ct > at))).astype(float)
    else:
        si, st = dow_state(ci, n), dow_state(ct, n)
        ok = si.notna() & st.notna()
        if mode == "either":
            on = ((si > 0) & (st > 0)).astype(float)
        else:
            regime = pd.Series(np.nan, index=ci.index)
            regime[(si > 0) & (st > 0)] = 1.0
            regime[(si < 0) & (st < 0)] = 0.0
            on = regime.ffill()
            ok &= on.notna()
            on = on.fillna(0.0)
    c = d.close[risk_on]
    if trend:
        on = on.where(~(c >= _sma(c, int(trend))), 1.0)
    on = on.where(ok, 0.0).fillna(0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_dow_theory_regime(rng: random.Random) -> dict:
    on, off = rng.choice(RISK_ON), rng.choice(RISK_OFF)
    ind = rng.choice(["DIA", "DIA", "SPY", "XLI"])
    params = {"industrials": ind, "transports": "IYT", "risk_on": on, "risk_off": off,
              "n": rng.choice([20, 42, 63, 100, 126, 189, 252]), "mode": rng.choice(["confirm", "confirm", "either", "relative"]),
              "ma": rng.choice([50, 100, 150, 200]), "trend": rng.choice([0, 0, 100, 200]),
              "freq": rng.choice(["D", "D", "W", "M"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("dow_theory_regime", [ind, "IYT"], on, off, params, overlays)


NEW_CATEGORIES["dow_theory_confirmation"] = {
    "families": ["dow_theory_regime"], "sprint": 13, "added": "2026-12-10",
    "summary": "Dow Theory: trust a market trend only when the industrials (DIA) and the transports (IYT) both "
               "confirm it with new highs or new lows; hold stocks in a confirmed bull market and step to bonds "
               "or cash once both averages confirm a bear market (or when they disagree, in the stricter mode).",
    "why": "factories make goods and transport companies ship them, so a rally the transports refuse to confirm "
           "lacks real economic demand; Hamilton's Dow Theory calls beat buy-and-hold on a risk-adjusted basis "
           "over 1902-1929 when re-tested with modern methods",
    "source": "Brown, Goetzmann & Kumar, 'The Dow Theory: William Peter Hamilton's Track Record Reconsidered' "
              "(Journal of Finance 1998); Hamilton, 'The Stock Market Barometer' (1922)",
    "url": "https://doi.org/10.1111/0022-1082.00049"}
SAMPLERS["dow_theory_regime"] = _sample_dow_theory_regime


# ---------------------------------------------------------------- sprint 14 (2026-12-10): global dollar cycle

DOLLAR_GLOBAL = ["EEM", "EFA", "VWO", "GLD", "DBC", "IWM"]   # assets that do best while the dollar weakens
DOLLAR_HOME = ["SPY", "QQQ", "IEF", "SHY", "cash"]            # where to wait while the dollar strengthens


def dollar_pressure(c: pd.Series, n: int, mode: str, ma: int, lookback: int) -> pd.Series:
    """How hard the dollar is pushing up, from data up to today only. 'ret': n-day log return; 'ma': log
    distance from its ma-day average; 'pct': rank of the n-day return within the last `lookback` days (0-1)."""
    lc = np.log(c.where(c > 0))
    n, ma, lookback = int(n), int(ma), int(lookback)
    if mode == "ma":
        return lc - lc.rolling(ma, min_periods=ma).mean()
    r = lc - lc.shift(n)
    if mode == "pct":
        return r.rolling(lookback, min_periods=lookback).rank(pct=True)
    return r


@family
def dollar_cycle_regime(d, dollar="UUP", risk_on="EEM", risk_off="SPY", n=63, signal="ret", thr=0.0, ma=100,
                        lookback=504, scale=False, trend=0, freq="D"):
    """The global dollar cycle: a rising dollar tightens financial conditions worldwide (dollar debt gets
    dearer, global banks cut lending), which hurts emerging markets, commodities, gold and small caps; a
    falling dollar loosens them. Measure the dollar (UUP) by `signal` ('ret' n-day return, 'ma' distance from
    its ma-day average, 'pct' percentile of the n-day return over `lookback` days; pct compares with
    0.5 + thr). Hold risk_on while the dollar's pressure is at or below thr, else risk_off ("cash" = flat).
    scale=True (pct only): weight on risk_on = 1 - percentile. trend > 0: only step out while risk_on is below
    its trend-day average."""
    p = dollar_pressure(d.close[dollar], n, signal, ma, lookback)
    ok = p.notna()
    if signal == "pct" and scale:
        on = (1.0 - p).clip(0, 1)
    else:
        line = 0.5 + float(thr) if signal == "pct" else float(thr)
        on = (p <= line).astype(float)
    c = d.close[risk_on]
    if trend:
        on = on.where(~(c >= _sma(c, int(trend))), 1.0)
    on = on.where(ok, 0.0).fillna(0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns and risk_off != risk_on:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_dollar_cycle_regime(rng: random.Random) -> dict:
    on = rng.choice(DOLLAR_GLOBAL + DOLLAR_GLOBAL + RISK_ON)
    off = rng.choice([x for x in DOLLAR_HOME + RISK_OFF if x != on])
    signal = rng.choice(["ret", "ret", "ma", "pct"])
    thr = {"ret": [-0.01, 0.0, 0.01, 0.02, 0.03], "ma": [-0.01, 0.0, 0.01, 0.02],
           "pct": [-0.1, 0.0, 0.1, 0.2, 0.3]}[signal]
    params = {"dollar": "UUP", "risk_on": on, "risk_off": off, "n": rng.choice([21, 42, 63, 126, 189, 252]),
              "signal": signal, "thr": rng.choice(thr), "ma": rng.choice([50, 100, 150, 200]),
              "lookback": rng.choice([252, 504, 756]), "scale": signal == "pct" and rng.random() < 0.4,
              "trend": rng.choice([0, 0, 100, 200]), "freq": rng.choice(["D", "D", "W", "M"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("dollar_cycle_regime", ["UUP"], on, off, params, overlays)


NEW_CATEGORIES["global_dollar_cycle"] = {
    "families": ["dollar_cycle_regime"], "sprint": 14, "added": "2026-12-10",
    "summary": "Follow the US dollar (UUP): hold emerging markets, foreign stocks, gold, commodities, small caps "
               "or US stocks while the dollar is flat or falling, and wait in US stocks, bonds or cash while it "
               "climbs hard (by its recent return, its distance from its average, or how unusual the rise is).",
    "why": "most cross-border borrowing is in dollars, so a rising dollar tightens credit around the world and "
           "drains risk appetite (the 'global dollar' channel), while the dollar factor carries a risk premium "
           "that pays off in bad times; dollar swings have been a strong lead on emerging-market and commodity "
           "returns",
    "source": "Bruno & Shin, 'Cross-Border Banking and Global Liquidity' (Review of Economic Studies 2015); "
              "Avdjiev, Du, Koch & Shin, 'The Dollar, Bank Leverage, and Deviations from Covered Interest Parity' "
              "(AER: Insights 2019); Lustig, Roussanov & Verdelhan, 'Countercyclical Currency Risk Premia' "
              "(JFE 2014)",
    "url": "https://doi.org/10.1093/restud/rdu042"}
SAMPLERS["dollar_cycle_regime"] = _sample_dollar_cycle_regime


# ---------------------------------------------------------------- sprint 15 (2026-12-10): inflation surge rotation

INFLATION_HEDGES = ["DBC", "GLD", "TIP", "XLE", "XLB", "SHY", "cash"]   # held while inflation is surging
INFLATION_GROWTH = ["SPY", "QQQ", "IWM", "XLK", "XLY", "SSO", "QLD"]    # held while it is calm


def inflation_pressure(close: pd.DataFrame, gauge: str, n: int, signal: str, lookback: int) -> pd.Series:
    """How fast inflation expectations are rising, from closes up to today only.
    gauge 'breakeven': n-day change of log(TIP / IEF) (inflation-protected minus nominal Treasuries of similar
    duration = the market's breakeven inflation); 'commodities': n-day log return of DBC; 'both': the average of
    the two (each in percentile form when signal is 'pct'). signal 'ret' returns the raw change, 'pct' its rank
    within the last `lookback` days (0-1)."""
    n, lookback = int(n), int(lookback)
    lc = np.log(close.where(close > 0))
    parts = []
    if gauge in ("breakeven", "both"):
        be = lc["TIP"] - lc["IEF"]
        parts.append(be - be.shift(n))
    if gauge in ("commodities", "both"):
        parts.append(lc["DBC"] - lc["DBC"].shift(n))
    if signal == "pct":
        parts = [p.rolling(lookback, min_periods=lookback).rank(pct=True) for p in parts]
    out = parts[0]
    for p in parts[1:]:
        out = (out + p) / 2.0
    return out


@family
def inflation_surge_regime(d, gauge="both", growth="SPY", hedge="DBC", n=63, signal="pct", thr=0.2,
                           lookback=504, trend=0, freq="D"):
    """Inflation surges are bad for stocks and nominal bonds but good for commodities, energy, materials, gold
    and TIPS. Measure inflation pressure with `gauge` (breakeven TIP/IEF, commodities DBC, or both). Hold
    `growth` while pressure is normal and switch to `hedge` ("cash" = flat) while it is surging: n-day change
    above thr ('ret') or its percentile above 0.5 + thr ('pct'). trend > 0: stay in growth anyway while growth
    is at or above its trend-day average (only rotate when stocks are also weakening)."""
    p = inflation_pressure(d.close, gauge, n, signal, lookback)
    ok = p.notna()
    line = 0.5 + float(thr) if signal == "pct" else float(thr)
    surge = (p > line).astype(float)
    c = d.close[growth]
    if trend:
        surge = surge.where(~(c >= _sma(c, int(trend))), 0.0)
    on = (1.0 - surge).where(ok, 0.0).fillna(0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[growth] = on.values
    if hedge != "cash" and hedge in w.columns and hedge != growth:
        w[hedge] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_inflation_surge_regime(rng: random.Random) -> dict:
    growth, hedge = rng.choice(INFLATION_GROWTH), rng.choice(INFLATION_HEDGES)
    gauge = rng.choice(["breakeven", "commodities", "both", "both"])
    signal = rng.choice(["pct", "pct", "ret"])
    thr = rng.choice([0.0, 0.1, 0.2, 0.3, 0.4]) if signal == "pct" else rng.choice([0.0, 0.01, 0.02, 0.04, 0.06])
    params = {"gauge": gauge, "growth": growth, "hedge": hedge, "n": rng.choice([21, 42, 63, 126, 189, 252]),
              "signal": signal, "thr": thr, "lookback": rng.choice([252, 504, 756]),
              "trend": rng.choice([0, 0, 100, 200]), "freq": rng.choice(["D", "D", "W", "M"])}
    members = (["TIP", "IEF"] if gauge != "commodities" else []) + (["DBC"] if gauge != "breakeven" else [])
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("inflation_surge_regime", members, growth, hedge, params, overlays)


NEW_CATEGORIES["inflation_surge_rotation"] = {
    "families": ["inflation_surge_regime"], "sprint": 15, "added": "2026-12-10",
    "summary": "Watch how fast inflation expectations rise (TIPS vs Treasuries breakeven, commodity prices, or "
               "both): hold US stocks while inflation is calm and rotate to commodities, energy, materials, gold, "
               "TIPS, short bonds or cash while it is surging.",
    "why": "rising inflation pushes up discount rates and squeezes margins, so stocks and nominal bonds do badly "
           "in inflation surges while real assets do well; across 8 US inflation regimes since 1926 equities "
           "averaged about -7% real a year and commodities about +20%, and market-implied breakevens catch "
           "these regimes early",
    "source": "Neville, Draaisma, Funnell, Harvey & Van Hemert, 'The Best Strategies for Inflationary Times' "
              "(SSRN 2021); Fama & Schwert, 'Asset Returns and Inflation' (JFE 1977)",
    "url": "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3813202"}
SAMPLERS["inflation_surge_regime"] = _sample_inflation_surge_regime


# ---------------------------------------------------------------- sprint 16 (2026-12-10): monetary policy stance

POLICY_RISK_ON = ["SPY", "QQQ", "IWM", "XLY", "XLF", "XLK", "SSO", "QLD"]   # rate-sensitive growth assets
POLICY_RISK_OFF = ["SHY", "BIL", "GLD", "XLP", "XLU", "cash"]               # where to wait while the Fed tightens


def policy_tightening(close: pd.DataFrame, gauge: str, n: int, signal: str, lookback: int) -> pd.Series:
    """How hard the market is pricing in tighter money, from closes up to today only (higher = tighter).
    gauge 'front': minus the n-day change of log(SHY / BIL) (2-year Treasuries falling against T-bills = the
    2-year yield, i.e. the expected Fed path, rising; dividing by BIL strips out the cash carry);
    'curve': the n-day change of log(SHY / IEF) (2-year beating 7-10-year Treasuries = the curve flattening from
    the front end, the classic late-tightening sign); 'both': the average of the two (in percentile form when
    signal is 'pct'). signal 'ret' returns the raw change, 'pct' its rank within the last `lookback` days."""
    n, lookback = int(n), int(lookback)
    lc = np.log(close.where(close > 0))
    parts = []
    if gauge in ("front", "both"):
        f = lc["SHY"] - lc["BIL"]
        parts.append(-(f - f.shift(n)))
    if gauge in ("curve", "both"):
        s = lc["SHY"] - lc["IEF"]
        parts.append(s - s.shift(n))
    if signal == "pct":
        parts = [p.rolling(lookback, min_periods=lookback).rank(pct=True) for p in parts]
    out = parts[0]
    for p in parts[1:]:
        out = (out + p) / 2.0
    return out


@family
def policy_stance_regime(d, gauge="front", risk_on="SPY", risk_off="SHY", n=63, signal="pct", thr=0.2,
                         lookback=504, scale=False, trend=0, freq="D"):
    """Don't fight the Fed: stocks earn most of their premium while monetary policy is easing or steady and
    little while it is tightening. Read the stance from Treasury ETFs (`gauge`: 'front' 2-year vs T-bills,
    'curve' 2-year vs 7-10-year, or 'both'). Hold `risk_on` unless tightening is unusually strong: n-day change
    above thr ('ret') or its percentile above 0.5 + thr ('pct'); then hold `risk_off` ("cash" = flat).
    scale=True (pct only): weight on risk_on = 1 - percentile. trend > 0: stay in risk_on anyway while it is at
    or above its trend-day average."""
    p = policy_tightening(d.close, gauge, n, signal, lookback)
    ok = p.notna()
    if signal == "pct" and scale:
        on = (1.0 - p).clip(0, 1)
    else:
        line = 0.5 + float(thr) if signal == "pct" else float(thr)
        on = (p <= line).astype(float)
    c = d.close[risk_on]
    if trend:
        on = on.where(~(c >= _sma(c, int(trend))), 1.0)
    on = on.where(ok, 0.0).fillna(0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns and risk_off != risk_on:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_policy_stance_regime(rng: random.Random) -> dict:
    on, off = rng.choice(POLICY_RISK_ON), rng.choice(POLICY_RISK_OFF)
    gauge = rng.choice(["front", "front", "curve", "both"])
    signal = rng.choice(["pct", "pct", "ret"])
    thr = (rng.choice([0.0, 0.1, 0.2, 0.3, 0.4]) if signal == "pct"
           else rng.choice([0.0, 0.002, 0.005, 0.01, 0.02]))
    params = {"gauge": gauge, "risk_on": on, "risk_off": off, "n": rng.choice([10, 21, 42, 63, 126, 189, 252]),
              "signal": signal, "thr": thr, "lookback": rng.choice([252, 504, 756]),
              "scale": signal == "pct" and rng.random() < 0.3,
              "trend": rng.choice([0, 0, 100, 200]), "freq": rng.choice(["D", "D", "W", "M"])}
    members = (["SHY", "BIL"] if gauge != "curve" else []) + (["SHY", "IEF"] if gauge != "front" else [])
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("policy_stance_regime", list(dict.fromkeys(members)), on, off, params, overlays)


NEW_CATEGORIES["monetary_policy_stance"] = {
    "families": ["policy_stance_regime"], "sprint": 16, "added": "2026-12-10",
    "summary": "Read whether the market expects the Fed to tighten (2-year Treasuries falling against T-bills, "
               "or the yield curve flattening from the front end): hold US stocks, tech, small caps, financials "
               "or 2x ETFs while money is easy or steady, and wait in short bonds, T-bills, gold, staples, "
               "utilities or cash while tightening is unusually strong.",
    "why": "tighter money raises discount rates and cuts credit and earnings growth, so US stock returns have "
           "been much higher in expansive than in restrictive Fed regimes (in the US and abroad), and the "
           "2-year yield moves ahead of the Fed's own rate changes, so ETF prices catch the turn early",
    "source": "Jensen, Mercer & Johnson, 'Business Conditions, Monetary Conditions, and Expected Security "
              "Returns' (JFE 1996); Conover, Jensen & Johnson, 'Monetary Environments and International Stock "
              "Returns' (JBF 1999); Estrella & Mishkin, 'The Yield Curve as a Predictor of US Recessions' "
              "(NY Fed 1996)",
    "url": "https://doi.org/10.1016/0304-405X(95)00862-9"}
SAMPLERS["policy_stance_regime"] = _sample_policy_stance_regime


# ---------------------------------------------------------------- sprint 17 (2026-12-10): oil shock underreaction

OIL_RISK_ON = ["SPY", "QQQ", "IWM", "XLY", "XLI", "EFA", "SSO", "QLD"]   # oil consumers / broad equity
OIL_RISK_OFF = ["IEF", "SHY", "GLD", "XLP", "XLU", "cash"]


def oil_shock(c: pd.Series, n: int, skip: int, signal: str, lookback: int) -> pd.Series:
    """The oil-price shock known at today's close (higher = oil rose more): the log change of `c` over the n days
    ending `skip` days ago ('ret'), or that change's percentile rank within the last `lookback` days ('pct').
    Uses closes up to today only."""
    n, skip, lookback = int(n), int(skip), int(lookback)
    lc = np.log(c.where(c > 0))
    chg = lc.shift(skip) - lc.shift(skip + n)
    if signal == "pct":
        return chg.rolling(lookback, min_periods=lookback).rank(pct=True)
    return chg


@family
def oil_shock_regime(d, oil="USO", risk_on="SPY", risk_off="IEF", n=21, skip=0, signal="pct", thr=0.2,
                     lookback=504, scale=False, trend=0, freq="M"):
    """Driesprong, Jacobsen & Maat: investors underreact to oil-price news, so a rise in oil predicts LOWER stock
    returns over the following weeks and a fall predicts higher ones. Hold `risk_on` unless the oil shock
    (n-day change of `oil`, ending `skip` days ago) is unusually large: change above thr ('ret') or its
    percentile above 0.5 + thr ('pct'); then hold `risk_off` ("cash" = flat). scale=True (pct only): weight on
    risk_on = 1 - percentile. trend > 0: stay in risk_on anyway while it is at or above its trend-day average."""
    p = oil_shock(d.close[oil], n, skip, signal, lookback)
    ok = p.notna()
    if signal == "pct" and scale:
        on = (1.0 - p).clip(0, 1)
    else:
        line = 0.5 + float(thr) if signal == "pct" else float(thr)
        on = (p <= line).astype(float)
    c = d.close[risk_on]
    if trend:
        on = on.where(~(c >= _sma(c, int(trend))), 1.0)
    on = on.where(ok, 0.0).fillna(0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns and risk_off != risk_on:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_oil_shock_regime(rng: random.Random) -> dict:
    on, off = rng.choice(OIL_RISK_ON), rng.choice(OIL_RISK_OFF)
    signal = rng.choice(["pct", "pct", "ret"])
    thr = (rng.choice([0.0, 0.1, 0.2, 0.3, 0.4]) if signal == "pct"
           else rng.choice([0.0, 0.02, 0.05, 0.1, 0.15, 0.2]))
    params = {"oil": "USO", "risk_on": on, "risk_off": off, "n": rng.choice([5, 10, 21, 42, 63, 126]),
              "skip": rng.choice([0, 0, 5, 10, 21]), "signal": signal, "thr": thr,
              "lookback": rng.choice([252, 504, 756]), "scale": signal == "pct" and rng.random() < 0.3,
              "trend": rng.choice([0, 0, 100, 200]), "freq": rng.choice(["D", "W", "M", "M"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("oil_shock_regime", ["USO"], on, off, params, overlays)


NEW_CATEGORIES["oil_shock_underreaction"] = {
    "families": ["oil_shock_regime"], "sprint": 17, "added": "2026-12-10",
    "summary": "Watch the oil price (USO): after an unusually large rise over the last 1 week to 6 months, step "
               "out of US stocks, tech, small caps, discretionary, industrials, developed markets or 2x ETFs "
               "into Treasuries, gold, staples, utilities or cash; hold them again once oil calms or falls.",
    "why": "oil is a cost for most of the economy, but investors are slow to work out what an oil move means for "
           "earnings, so stock markets react to oil news with a lag of weeks: rising oil predicts lower and "
           "falling oil higher stock returns, in the US and in most of 48 countries, out of sample",
    "source": "Driesprong, Jacobsen & Maat, 'Striking Oil: Another Puzzle?' (JFE 2008); Narayan & Sharma, "
              "'New Evidence on Oil Price and Firm Returns' (JBF 2011)",
    "url": "https://doi.org/10.1016/j.jfineco.2007.07.008"}
SAMPLERS["oil_shock_regime"] = _sample_oil_shock_regime


# ---------------------------------------------------------------- sprint 18 (2026-12-10): flight-to-safety episodes

FTS_STOCKS = ["SPY", "QQQ", "IWM"]                     # the market whose sell-off is watched
FTS_HAVENS = ["TLT", "IEF", "GLD"]                     # the haven investors flee to
FTS_RISK_ON = ["SPY", "QQQ", "IWM", "EFA", "XLK", "SSO", "QLD"]
FTS_RISK_OFF = ["IEF", "SHY", "TLT", "GLD", "XLP", "cash"]


def fts_count(stock: pd.Series, haven: pd.Series, z: float, vol: int, n: int) -> pd.Series:
    """Number of flight-to-safety days in the last n days, known at today's close. A flight-to-safety day is one
    where the stock market fell by more than z of its own daily volatility AND the haven rose by more than z of
    its own volatility (volatility = standard deviation of the previous `vol` days, so today's move is not in
    it). NaN until enough history exists."""
    z, vol, n = float(z), int(vol), int(n)
    rs, rh = stock.pct_change(), haven.pct_change()
    ss = rs.rolling(vol, min_periods=vol).std().shift(1)
    sh = rh.rolling(vol, min_periods=vol).std().shift(1)
    day = ((rs < -z * ss) & (rh > z * sh)).astype(float).where(ss.notna() & sh.notna())
    return day.rolling(n, min_periods=n).sum()


@family
def flight_to_safety_regime(d, stock="SPY", haven="TLT", risk_on="SPY", risk_off="IEF", z=1.0, vol=63, n=21, k=2,
                            trend=0, freq="D"):
    """Baele, Bekaert, Inghelbrecht & Wei: flight-to-safety episodes (stocks fall sharply on the same day the haven
    rallies sharply) cluster and mark stress that keeps hurting stocks for weeks. Hold `risk_on` unless the last
    n days had at least k flight-to-safety days (stock down more than z daily sigmas and haven up more than z
    sigmas); then hold `risk_off` ("cash" = flat). trend > 0: stay in risk_on anyway while it is at or above its
    trend-day average."""
    cnt = fts_count(d.close[stock], d.close[haven], z, vol, n)
    ok = cnt.notna()
    on = (cnt < int(k)).astype(float)
    c = d.close[risk_on]
    if trend:
        on = on.where(~(c >= _sma(c, int(trend))), 1.0)
    on = on.where(ok, 0.0).fillna(0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns and risk_off != risk_on:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_flight_to_safety_regime(rng: random.Random) -> dict:
    stock, haven = rng.choice(FTS_STOCKS), rng.choice(FTS_HAVENS)
    on = rng.choice(FTS_RISK_ON)
    off = rng.choice([x for x in FTS_RISK_OFF if x != on])
    params = {"stock": stock, "haven": haven, "risk_on": on, "risk_off": off,
              "z": rng.choice([0.5, 0.75, 1.0, 1.25, 1.5, 2.0]), "vol": rng.choice([21, 63, 126, 252]),
              "n": rng.choice([5, 10, 21, 42, 63]), "k": rng.choice([1, 2, 3, 4, 6]),
              "trend": rng.choice([0, 0, 100, 200]), "freq": rng.choice(["D", "D", "W", "M"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("flight_to_safety_regime", sorted({stock, haven}), on, off, params, overlays)


NEW_CATEGORIES["flight_to_safety_episodes"] = {
    "families": ["flight_to_safety_regime"], "sprint": 18, "added": "2026-12-10",
    "summary": "Count 'flight to safety' days: stocks (SPY, QQQ or IWM) fall sharply on the same day Treasuries "
               "or gold rally sharply. After a cluster of them in the last 1 week to 3 months, step out of "
               "stocks, tech, small caps, developed markets or 2x ETFs into Treasuries, gold, staples or cash; "
               "go back once the cluster fades.",
    "why": "a flight to safety is investors dumping risk all at once, which happens only in real stress; the "
           "episodes cluster, come with jumps in volatility and drops in sentiment, and stocks keep doing "
           "worse than bonds while they last, so a joint stock-down/haven-up count is a sharper stress gauge "
           "than price trend or volatility alone",
    "source": "Baele, Bekaert, Inghelbrecht & Wei, 'Flights to Safety' (RFS 2020); Baur & Lucey, 'Is Gold a "
              "Hedge or a Safe Haven?' (Financial Review 2010)",
    "url": "https://www.nber.org/papers/w19095"}
SAMPLERS["flight_to_safety_regime"] = _sample_flight_to_safety_regime


# ---------------------------------------------------------------- sprint 19 (2026-12-10): momentum panic states

PANIC_ASSETS = ["SPY", "QQQ", "IWM", "EFA", "EEM", "TLT", "IEF", "GLD", "DBC"]   # cross-asset universe
PANIC_UNIVERSES = {"sectors": SECTORS, "assets": PANIC_ASSETS}
PANIC_MARKETS = ["SPY", "QQQ", "IWM"]
PANIC_SAFE = ["IEF", "SHY", "GLD", "XLP", "cash"]


def panic_state(c: pd.Series, bear_n: int, bear_thr: float, vol_n: int, vol_q: float, lookback: int) -> pd.Series:
    """Daniel-Moskowitz 'panic state', known at today's close: the market's bear_n-day return is below bear_thr
    AND (unless vol_q >= 1) its vol_n-day realized volatility is at or above its own vol_q quantile over the last
    `lookback` days. Returns 1.0 (panic) / 0.0 (calm), NaN until enough history."""
    bear_n, vol_n, lookback = int(bear_n), int(vol_n), int(lookback)
    past = c / c.shift(bear_n) - 1.0
    bear = past < float(bear_thr)
    ok = past.notna()
    if float(vol_q) < 1.0:
        vol = c.pct_change().rolling(vol_n, min_periods=vol_n).std()
        line = vol.rolling(lookback, min_periods=lookback // 2).quantile(float(vol_q))
        bear = bear & (vol >= line)
        ok = ok & vol.notna() & line.notna()
    return bear.astype(float).where(ok)


@family
def panic_state_momentum(d, members=tuple(SECTORS), market="SPY", safe="IEF", bear_n=504, bear_thr=0.0,
                         vol_n=126, vol_q=0.5, lookback=1260, mom_n=252, skip=21, top_k=3, panic_mode="index",
                         rev_n=252, freq="M"):
    """Daniel & Moskowitz, 'Momentum Crashes': momentum pays in calm or rising markets but crashes in 'panic
    states', after a bear market (market return over the last ~2 years below zero) while volatility is high,
    because the beaten-down losers rebound hardest when the market turns. Hold the top_k members by
    mom_n-day return (skipping the last `skip` days), equal weight, except in a panic state (`panic_state` on
    `market`): then panic_mode "index" holds the market, "reversal" holds the bottom top_k by rev_n-day return
    (the losers that rebound), "off" holds `safe` ("cash" = flat)."""
    mem = [m for m in members if m in d.close.columns]
    c = d.close[mem]
    p = panic_state(d.close[market], bear_n, bear_thr, vol_n, vol_q, lookback)
    ok = p.notna().to_numpy()
    panic = (p == 1.0).to_numpy()
    k = max(1, min(int(top_k), len(mem)))
    mom = c.shift(int(skip)).pct_change(int(mom_n))
    pick = _top_k(mom, k).astype(float) / k
    full = (pick.sum(axis=1) > 0.99).to_numpy()
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[mem] = pick.where(pd.Series(ok & ~panic & full, index=c.index), 0.0, axis=0)
    if panic_mode == "reversal":
        rev = _top_k(c.pct_change(int(rev_n)), k, ascending=True).astype(float) / k
        rfull = (rev.sum(axis=1) > 0.99).to_numpy()
        w[mem] = w[mem] + rev.where(pd.Series(ok & panic & rfull, index=c.index), 0.0, axis=0)
    elif panic_mode == "index":
        w[market] = w[market] + np.where(ok & panic, 1.0, 0.0)
    elif safe != "cash" and safe in w.columns:
        w[safe] = w[safe] + np.where(ok & panic, 1.0, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_panic_state_momentum(rng: random.Random) -> dict:
    uni = rng.choice(list(PANIC_UNIVERSES))
    members = PANIC_UNIVERSES[uni]
    market, safe = rng.choice(PANIC_MARKETS), rng.choice(PANIC_SAFE)
    mode = rng.choice(["index", "reversal", "off"])
    params = {"members": members, "market": market, "safe": safe,
              "bear_n": rng.choice([126, 252, 504]), "bear_thr": rng.choice([0.0, 0.0, -0.05, -0.1]),
              "vol_n": rng.choice([21, 63, 126]), "vol_q": rng.choice([0.5, 0.6, 0.7, 0.8, 1.0]),
              "lookback": rng.choice([756, 1260]), "mom_n": rng.choice([63, 126, 189, 252]),
              "skip": rng.choice([0, 5, 21]), "top_k": rng.choice([1, 2, 3, 4]), "panic_mode": mode,
              "rev_n": rng.choice([126, 252, 504]), "freq": rng.choice(["W", "M", "M"])}
    trade = list(members)
    if mode == "index":
        trade.append(market)
    elif mode == "off" and safe != "cash":
        trade.append(safe)
    trade = list(dict.fromkeys(trade))
    overlays = ["vol_target"] if rng.random() < 0.25 else []
    syms = list(dict.fromkeys(list(members) + [market] + trade + ["SPY"]))
    return {"family": "panic_state_momentum", "symbols": syms, "trade_symbols": trade, "params": params,
            "overlays": overlays}


NEW_CATEGORIES["momentum_panic_states"] = {
    "families": ["panic_state_momentum"], "sprint": 19, "added": "2026-12-10",
    "summary": "Hold the strongest sectors (or the strongest of stocks, small caps, foreign, emerging, bonds, gold "
               "and commodities), except in a 'panic state': the market (SPY, QQQ or IWM) is down over the last "
               "6 months to 2 years while its volatility is high. Then hold the index, buy the biggest losers, or "
               "wait in Treasuries, gold, staples or cash.",
    "why": "momentum's big crashes (1932, 2009) all came in panic states: after a bear market with high "
           "volatility, the beaten-down losers carry the most market risk and rebound hardest when the market "
           "turns, so the winners lag badly; the state is known in advance and avoiding it roughly doubles "
           "momentum's Sharpe ratio in the paper, across US stocks, countries and asset classes",
    "source": "Daniel & Moskowitz, 'Momentum Crashes' (JFE 2016); Barroso & Santa-Clara, 'Momentum Has Its "
              "Moments' (JFE 2015)",
    "url": "https://doi.org/10.1016/j.jfineco.2015.12.002"}
SAMPLERS["panic_state_momentum"] = _sample_panic_state_momentum


# ---------------------------------------------------------------- sprint 20 (2026-12-11): housing leads the cycle

HOUSING_SIGNALS = ["ITB", "XHB"]                      # homebuilder ETFs (2006+)
HOUSING_BASES = ["SPY", "IWM", "cash"]                # relative to the market, small caps, or on its own
HOUSING_RISK_ON = ["SPY", "QQQ", "IWM", "XLY", "XLF", "XLK", "SSO", "QLD"]
HOUSING_RISK_OFF = ["IEF", "SHY", "TLT", "GLD", "XLP", "XLU", "cash"]


def housing_health(d, signal: str, base: str, mode: str, n: int, thr: float) -> pd.Series:
    """1.0 while homebuilders look healthy at today's close, 0.0 when they roll over, NaN until enough history.
    The line is the homebuilder ETF itself (base "cash") or its ratio to `base`. mode "ma": line above its n-day
    average (thr = required margin, e.g. -0.02 tolerates 2% below); "ret": the line's n-day return above thr;
    "high": the line less than thr below its n-day high (thr = allowed drawdown from that high, e.g. 0.15)."""
    s = d.close[signal]
    line = s if base == "cash" else s / d.close[base]
    n = int(n)
    if mode == "ma":
        ref = _sma(line, n)
        ok = (line / ref - 1.0) > float(thr)
    elif mode == "ret":
        ref = line.shift(n)
        ok = (line / ref - 1.0) > float(thr)
    else:  # "high"
        ref = line.rolling(n, min_periods=n).max()
        ok = (line / ref - 1.0) > -abs(float(thr))
    return ok.astype(float).where(ref.notna() & line.notna())


@family
def housing_lead_regime(d, signal="ITB", base="SPY", mode="ma", n=126, thr=0.0, confirm=1, risk_on="SPY",
                        risk_off="IEF", trend=0, freq="W"):
    """Leamer, 'Housing IS the Business Cycle': residential investment turns down well before recessions, and
    homebuilder stocks price that turn early. Hold `risk_on` while homebuilders are healthy (`housing_health`)
    for `confirm` closes in a row; when they roll over, hold `risk_off` ("cash" = flat). trend > 0 keeps
    risk_on anyway while it is above its own trend-day average (only exit when both housing and price weaken)."""
    h = housing_health(d, signal, base, mode, n, thr)
    ok = h.notna()
    k = max(1, int(confirm))
    bad = (h == 0.0).astype(float)
    good = (h == 1.0).astype(float)
    # switch only after `confirm` closes in a row agree; in between keep the previous state (no look-ahead)
    sig = pd.Series(np.nan, index=h.index)
    sig[good.rolling(k, min_periods=k).sum() >= k] = 1.0
    sig[bad.rolling(k, min_periods=k).sum() >= k] = 0.0
    on = sig.ffill()
    if trend:
        c = d.close[risk_on]
        on = on.where(~(c >= _sma(c, int(trend))), 1.0)
    on = on.where(ok, 0.0).fillna(0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns and risk_off != risk_on:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_housing_lead_regime(rng: random.Random) -> dict:
    signal, base = rng.choice(HOUSING_SIGNALS), rng.choice(HOUSING_BASES)
    mode = rng.choice(["ma", "ret", "high"])
    on = rng.choice(HOUSING_RISK_ON)
    off = rng.choice([x for x in HOUSING_RISK_OFF if x != on])
    thr = {"ma": [-0.03, -0.01, 0.0, 0.01], "ret": [-0.1, -0.05, 0.0, 0.03],
           "high": [0.1, 0.15, 0.2, 0.3]}[mode]
    params = {"signal": signal, "base": base, "mode": mode,
              "n": rng.choice([21, 42, 63, 126, 189, 252]), "thr": rng.choice(thr),
              "confirm": rng.choice([1, 3, 5, 10]), "risk_on": on, "risk_off": off,
              "trend": rng.choice([0, 0, 100, 200]), "freq": rng.choice(["D", "W", "W", "M"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    members = [signal] + ([base] if base != "cash" else [])
    return _idea("housing_lead_regime", sorted(set(members)), on, off, params, overlays)


NEW_CATEGORIES["housing_leads_the_cycle"] = {
    "families": ["housing_lead_regime"], "sprint": 20, "added": "2026-12-11",
    "summary": "Watch homebuilder stocks (ITB or XHB), on their own or against SPY or small caps. While they hold "
               "up (above their 1-12 month average, positive return, or near their high), hold stocks, tech, "
               "small caps, consumer, financials or 2x ETFs; once they roll over, wait in Treasuries, gold, "
               "staples, utilities or cash.",
    "why": "housing is the most interest-rate-sensitive part of the economy and turns down first: residential "
           "investment led 8 of 10 US recessions by several quarters, and homebuilder stocks price that turn "
           "(they peaked in 2005, two years before the 2007 market top), so their weakness is an early, "
           "economically grounded warning that a slower price trend on the index itself misses",
    "source": "Leamer, 'Housing IS the Business Cycle' (NBER w13428, Jackson Hole 2007)",
    "url": "https://www.nber.org/papers/w13428"}
SAMPLERS["housing_lead_regime"] = _sample_housing_lead_regime


# --- Sprint 21: precious-metals fear gauge (gold vs silver) ----------------------------------------------------
METAL_FEAR = ["GLD", "IAU"]                            # safe-haven gold
METAL_INDUSTRIAL = ["SLV"]                             # silver: half industrial demand, cyclical
METAL_RISK_ON = ["SPY", "QQQ", "IWM", "EFA", "EEM", "XLK", "XLY", "SSO", "QLD"]
METAL_RISK_OFF = ["IEF", "SHY", "TLT", "GLD", "XLP", "XLU", "cash"]


def metal_fear(d, fear: str, industrial: str, n: int) -> tuple:
    """(level, change) of the gold-to-silver ratio at today's close: level = the ratio's percentile rank within
    its last n closes (0..1), change = the ratio's n/4-day log change. NaN until enough history."""
    ratio = np.log(d.close[fear] / d.close[industrial])
    n = int(n)
    level = ratio.rolling(n, min_periods=n).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)
    change = ratio - ratio.shift(max(5, n // 4))
    return level, change


@family
def metal_fear_regime(d, fear="GLD", industrial="SLV", n=252, mode="contrarian", hi=0.8, lo=0.2, risk_on="SPY",
                      risk_off="IEF", trend=0, freq="W"):
    """Huang & Kilic (JFE 2019): the price of gold relative to an industrial precious metal measures tail-risk
    fear and predicts stock returns. mode "contrarian" (the paper's sign): a ratio in the top `hi` of its n-day
    range means fear is priced in -> hold risk_on; in the bottom `lo` (complacency) -> risk_off; between keep the
    previous state. mode "trend": a rising ratio (fear building, n/4-day change > 0) -> risk_off, falling -> risk_on.
    trend > 0 only lets risk_on be held while it is above its trend-day average."""
    level, change = metal_fear(d, fear, industrial, n)
    if mode == "trend":
        ok = change.notna()
        on = (change <= 0).astype(float).where(ok)
    else:
        ok = level.notna()
        sig = pd.Series(np.nan, index=level.index)
        sig[level >= float(hi)] = 1.0
        sig[level <= float(lo)] = 0.0
        on = sig.where(ok).ffill().fillna(1.0).where(ok)
    if trend:
        c = d.close[risk_on]
        on = on.where(c >= _sma(c, int(trend)), 0.0)
    on = on.where(ok, 0.0).fillna(0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns and risk_off != risk_on:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_metal_fear_regime(rng: random.Random) -> dict:
    fear, ind = rng.choice(METAL_FEAR), rng.choice(METAL_INDUSTRIAL)
    on = rng.choice(METAL_RISK_ON)
    off = rng.choice([x for x in METAL_RISK_OFF if x != on and x != fear])
    params = {"fear": fear, "industrial": ind, "n": rng.choice([63, 126, 252, 504, 756]),
              "mode": rng.choice(["contrarian", "contrarian", "trend"]),
              "hi": rng.choice([0.6, 0.7, 0.8, 0.9]), "lo": rng.choice([0.1, 0.2, 0.3, 0.4]),
              "risk_on": on, "risk_off": off, "trend": rng.choice([0, 0, 100, 200]),
              "freq": rng.choice(["D", "W", "W", "M"])}
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("metal_fear_regime", sorted({fear, ind}), on, off, params, overlays)


NEW_CATEGORIES["precious_metals_fear_gauge"] = {
    "families": ["metal_fear_regime"], "sprint": 21, "added": "2026-12-12",
    "summary": "Track gold's price against silver (GLD or IAU vs SLV). When gold is unusually expensive versus "
               "silver for the last 3 months to 3 years (fear is priced in), hold stocks, tech, small caps, "
               "foreign or 2x ETFs; when it is unusually cheap (complacency), wait in Treasuries, staples, "
               "utilities or cash. A trend variant steps aside while the ratio is rising.",
    "why": "gold is a pure safe haven while silver is half an industrial metal, so their ratio reads how much "
           "disaster risk investors are paying to avoid; Huang and Kilic show a high gold-to-platinum ratio "
           "predicts higher stock returns (fear premium earned later), in and out of sample, beyond the usual "
           "predictors, and silver is the liquid ETF stand-in for the industrial metal",
    "source": "Huang & Kilic, 'Gold, platinum, and expected stock returns' (Journal of Financial Economics, 2019)",
    "url": "https://doi.org/10.1016/j.jfineco.2018.11.004"}
SAMPLERS["metal_fear_regime"] = _sample_metal_fear_regime


# --- Sprint 22: defensive leadership (utilities / staples / Treasuries leading the market) -------------------
DEF_LEADERS = ["XLU", "XLP", "TLT", "IEF", "GLD"]      # defensive, rate-sensitive leaders
DEF_MARKETS = ["SPY", "IWM", "QQQ", "XLK"]             # what the leader is measured against
DEF_RISK_ON = ["SPY", "QQQ", "IWM", "XLK", "XLY", "EFA", "SSO", "QLD", "UPRO"]
DEF_RISK_OFF = ["IEF", "TLT", "SHY", "XLU", "XLP", "GLD", "cash"]


def defensive_lead(d, leader: str, market: str, n: int, smooth: int) -> pd.Series:
    """Leader's n-day return minus market's n-day return at today's close, averaged over the last `smooth`
    days (> 0 = the defensive leader is outperforming). NaN until enough history."""
    lc, mc = d.close[leader], d.close[market]
    rel = (lc / lc.shift(int(n)) - 1.0) - (mc / mc.shift(int(n)) - 1.0)
    s = max(1, int(smooth))
    return rel.rolling(s, min_periods=s).mean() if s > 1 else rel


@family
def defensive_lead_regime(d, leader="XLU", market="SPY", n=20, smooth=1, margin=0.0, leader2="none",
                          combine="any", risk_on="SPY", risk_off="IEF", trend=0, freq="W"):
    """Gayed & Bilello (2014 Dow Award): when utilities beat the market over the last ~4 weeks, volatility and
    crash risk rise next, so hold risk_off; otherwise hold risk_on (incl. 2x/3x). `leader` (and optional
    `leader2`) is a defensive ETF; it 'leads' when its n-day return beats `market`'s by more than `margin`.
    combine "any": either leader leading -> risk_off; "all": both must lead. trend > 0 only holds risk_on
    while it is above its trend-day average."""
    rel = defensive_lead(d, leader, market, n, smooth)
    ok = rel.notna()
    lead = rel > float(margin)
    if leader2 != "none" and leader2 in d.close.columns and leader2 != leader:
        rel2 = defensive_lead(d, leader2, market, n, smooth)
        ok = ok & rel2.notna()
        lead2 = rel2 > float(margin)
        lead = (lead | lead2) if combine == "any" else (lead & lead2)
    on = (~lead).astype(float)
    if trend:
        c = d.close[risk_on]
        on = on.where(c >= _sma(c, int(trend)), 0.0)
    on = on.where(ok, 0.0).fillna(0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns and risk_off != risk_on:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_defensive_lead_regime(rng: random.Random) -> dict:
    leader, market = rng.choice(DEF_LEADERS), rng.choice(DEF_MARKETS)
    leader2 = rng.choice(["none", "none"] + [x for x in DEF_LEADERS if x != leader])
    on = rng.choice(DEF_RISK_ON)
    off = rng.choice([x for x in DEF_RISK_OFF if x != on])
    params = {"leader": leader, "market": market, "n": rng.choice([5, 10, 15, 20, 30, 40, 63, 126]),
              "smooth": rng.choice([1, 1, 3, 5]), "margin": rng.choice([0.0, 0.0, 0.005, 0.01, 0.02]),
              "leader2": leader2, "combine": rng.choice(["any", "all"]), "risk_on": on, "risk_off": off,
              "trend": rng.choice([0, 0, 100, 200]), "freq": rng.choice(["D", "W", "W", "M"])}
    members = [leader, market] + ([leader2] if leader2 != "none" else [])
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("defensive_lead_regime", sorted(set(members)), on, off, params, overlays)


NEW_CATEGORIES["defensive_leadership"] = {
    "families": ["defensive_lead_regime"], "sprint": 22, "added": "2026-12-13",
    "summary": "Compare a defensive ETF (utilities XLU, staples XLP, Treasuries TLT/IEF or gold) with the market "
               "(SPY, IWM, QQQ or XLK) over the last 1 to 26 weeks. While the defensive one is ahead, wait in "
               "Treasuries, staples, utilities, gold or cash; while the market leads, hold stocks, tech, small "
               "caps, foreign or 2x/3x ETFs. Variants need one or both of two defensive leaders.",
    "why": "utilities are bond-like and rate-sensitive, so money rotating into them ahead of the market signals "
           "falling rate expectations and rising caution among informed investors; Gayed and Bilello find "
           "volatility and extreme down days cluster after utilities lead (1926-2013), and a weekly rotation "
           "on that signal beat buy-and-hold with lower drawdowns",
    "source": "Gayed & Bilello, 'An Intermarket Approach to Beta Rotation: The Strategy, Signal and Power of "
              "Utilities' (2014 Charles H. Dow Award, CMT Association)",
    "url": "https://content.cmtassociation.org/a/an-intermarket-approach-to-beta-rotation"}
SAMPLERS["defensive_lead_regime"] = _sample_defensive_lead_regime


# --- Sprint 23: carry-trade unwind (funding currencies surging against high-yield currencies) ----------------
CARRY_FUNDING = ["FXY", "FXF"]                         # low-rate currencies carry traders borrow (yen, franc)
CARRY_TARGET = ["FXA", "FXC", "FXB", "FXE", "none"]    # currencies they buy; "none" = against the US dollar
CARRY_RISK_ON = ["SPY", "QQQ", "IWM", "XLK", "EEM", "EFA", "SSO", "QLD", "UPRO"]
CARRY_RISK_OFF = ["IEF", "TLT", "SHY", "GLD", "XLP", "XLU", "FXY", "cash"]


def carry_stress(d, funding: str, target: str, n: int, vol_n: int) -> pd.Series:
    """n-day log change of the funding currency (against `target`, or the US dollar when "none") at today's
    close, in units of its own n-day standard deviation (daily vol over the last vol_n days x sqrt(n)).
    Large positive = carry trades being unwound. NaN until enough history."""
    fx = np.log(d.close[funding])
    if target != "none":
        fx = fx - np.log(d.close[target])
    vol = fx.diff().rolling(int(vol_n), min_periods=int(vol_n)).std() * np.sqrt(int(n))
    return (fx - fx.shift(int(n))) / vol.where(vol > 0)


@family
def carry_unwind_regime(d, funding="FXY", target="FXA", n=10, vol_n=126, enter=1.0, exit=0.0, risk_on="SPY",
                        risk_off="IEF", trend=0, freq="W"):
    """Brunnermeier, Nagel & Pedersen (2008): carry trades (borrow yen/francs, buy high-yield currencies) crash
    when speculators lose funding, at the same time as risk appetite falls. When the funding currency's n-day
    move exceeds `enter` standard deviations an unwind is on -> risk_off, until the move drops to `exit` or
    below; otherwise risk_on. trend > 0 only holds risk_on while it is above its trend-day average."""
    z = carry_stress(d, funding, target, n, vol_n)
    ok = z.notna()
    sig = pd.Series(np.nan, index=z.index)
    sig[z <= float(exit)] = 1.0
    sig[z > float(enter)] = 0.0
    on = sig.ffill().fillna(1.0)
    if trend:
        c = d.close[risk_on]
        on = on.where(c >= _sma(c, int(trend)), 0.0)
    on = on.where(ok, 0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns and risk_off != risk_on:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_carry_unwind_regime(rng: random.Random) -> dict:
    funding, target = rng.choice(CARRY_FUNDING), rng.choice(CARRY_TARGET)
    on, off = rng.choice(CARRY_RISK_ON), rng.choice(CARRY_RISK_OFF)
    params = {"funding": funding, "target": target, "n": rng.choice([3, 5, 10, 15, 21, 42, 63]),
              "vol_n": rng.choice([63, 126, 252]), "enter": rng.choice([0.5, 0.75, 1.0, 1.5, 2.0]),
              "exit": rng.choice([-0.5, 0.0, 0.0, 0.25]), "risk_on": on, "risk_off": off,
              "trend": rng.choice([0, 0, 100, 200]), "freq": rng.choice(["D", "D", "W", "W"])}
    members = [funding] + ([target] if target != "none" else [])
    overlays = ["vol_target"] if rng.random() < 0.2 else []
    return _idea("carry_unwind_regime", members, on, off, params, overlays)


NEW_CATEGORIES["carry_trade_unwind"] = {
    "families": ["carry_unwind_regime"], "sprint": 23, "added": "2027-01-01",
    "summary": "Watch the currencies traders borrow (yen FXY, Swiss franc FXF) against the ones they buy "
               "(Australian, Canadian, British, euro or the US dollar). When the borrowed currency jumps unusually "
               "hard over 3 to 63 days, wait in Treasuries, gold, staples, utilities, yen or cash until the jump "
               "fades; otherwise hold stocks, tech, small caps, foreign or 2x/3x ETFs.",
    "why": "carry traders borrow cheap yen and francs to buy riskier assets; when losses or tighter funding force "
           "them out they must buy those currencies back and sell risky assets together, so a sharp yen or franc "
           "jump shows forced selling that can spread to stocks; Brunnermeier, Nagel and Pedersen document these "
           "crashes and their link to falling risk appetite and funding liquidity",
    "source": "Brunnermeier, Nagel & Pedersen, 'Carry Trades and Currency Crashes' (NBER Macroeconomics Annual 2008)",
    "url": "https://www.nber.org/papers/w14473"}
SAMPLERS["carry_unwind_regime"] = _sample_carry_unwind_regime


# --- Sprints 24-27 (2027-01-02): shared helpers --------------------------------------------------------------
SYS_BASKETS = {                                        # baskets whose joint behaviour is measured
    "sectors": SECTORS,
    "assets": ["SPY", "EFA", "EEM", "TLT", "GLD", "DBC"],
    "stocks_bonds_gold": ["SPY", "TLT", "GLD"],
    "world": ["SPY", "IWM", "EFA", "EEM"],
    "credit": ["SPY", "IWM", "HYG", "LQD", "TLT"]}
SYS_RISK_ON = ["SPY", "QQQ", "IWM", "XLK", "SMH", "EFA", "SSO", "QLD", "UPRO", "TQQQ"]
SYS_RISK_OFF = ["IEF", "TLT", "SHY", "GLD", "XLP", "XLU", "cash"]


def rolling_moments(r: pd.DataFrame, n: int, lag: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """(mean [T,k], covariance [T,k,k]) of the columns over the n rows ending `lag` rows before each row; NaN until
    all n rows are complete."""
    x = r.values
    k = x.shape[1]
    good = np.isfinite(x).all(axis=1)
    mean = np.full(x.shape, np.nan)
    cov = np.full((len(x), k, k), np.nan)
    if not good.any():
        return mean, cov
    z = np.where(good[:, None], x, 0.0)
    cz = np.concatenate([np.zeros((1, k)), np.cumsum(z, axis=0)])
    cp = np.concatenate([np.zeros((1, k, k)), np.cumsum(z[:, :, None] * z[:, None, :], axis=0)])
    cg = np.concatenate([[0], np.cumsum(good)])
    end = np.arange(len(x)) + 1 - int(lag)             # window = rows [end - n, end)
    ok = end >= n
    ok[ok] = cg[end[ok]] - cg[end[ok] - n] == n
    e = end[ok]
    m = (cz[e] - cz[e - n]) / n
    mean[ok] = m
    cov[ok] = ((cp[e] - cp[e - n]) / n - m[:, :, None] * m[:, None, :]) * n / (n - 1)
    return mean, cov


def _switch(d, on: pd.Series, risk_on: str, risk_off: str, trend: int, freq: str) -> pd.DataFrame:
    """Weights from a 1 / 0 / NaN (not enough history = flat) state; trend > 0 also needs risk_on above its average."""
    ok = on.notna()
    if trend:
        c = d.close[risk_on]
        on = on.where(c >= _sma(c, int(trend)), 0.0)
    on = on.where(ok, 0.0)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    w[risk_on] = on.values
    if risk_off != "cash" and risk_off in w.columns and risk_off != risk_on:
        w[risk_off] = np.where(ok, 1.0 - on.values, 0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _hysteresis(x: pd.Series, off_above: float, on_below: float) -> pd.Series:
    """0 once x > off_above, 1 once x <= on_below, previous state in between (starts at 1), NaN without history."""
    sig = pd.Series(np.nan, index=x.index)
    sig[x <= on_below] = 1.0
    sig[x > off_above] = 0.0
    return sig.ffill().fillna(1.0).where(x.notna())


# --- Sprint 24: financial turbulence (statistically unusual days across assets) ------------------------------

def turbulence(d, members, lookback: int) -> pd.Series:
    """Kritzman-Li turbulence of each day: squared Mahalanobis distance of that day's returns from the mean and
    covariance of the `lookback` days BEFORE it, divided by the number of assets (about 1 = an ordinary day)."""
    r = d.close[list(members)].pct_change()
    mean, cov = rolling_moments(r, int(lookback), lag=1)
    k = r.shape[1]
    out = np.full(len(r), np.nan)
    ok = np.isfinite(mean).all(axis=1) & np.isfinite(r.values).all(axis=1)
    if ok.any():
        ridge = np.einsum("tii->t", cov[ok])[:, None, None] / k * 1e-4 * np.eye(k) + 1e-14 * np.eye(k)
        dev = (r.values - mean)[ok]
        out[ok] = np.einsum("ti,ti->t", dev, np.linalg.solve(cov[ok] + ridge, dev[:, :, None])[:, :, 0]) / k
    return pd.Series(out, index=r.index)


@family
def turbulence_regime(d, members=tuple(SECTORS), lookback=504, smooth=10, rank_n=504, off_q=0.8, on_q=0.6,
                      risk_on="SPY", risk_off="IEF", trend=0, freq="W"):
    """Hold risk_on until the smoothed turbulence index ranks above `off_q` of its last rank_n days, then risk_off
    until it ranks at `on_q` or below. Turbulence is persistent and returns to risk are poor while it is high."""
    t = turbulence(d, members, lookback)
    t = t.rolling(int(smooth), min_periods=int(smooth)).mean()
    rank = t.rolling(int(rank_n), min_periods=int(rank_n)).rank(pct=True)
    return _switch(d, _hysteresis(rank, float(off_q), float(on_q)), risk_on, risk_off, trend, freq)


def _sys_idea(rng: random.Random, fam: str, baskets: list[str], params: dict) -> dict:
    members = SYS_BASKETS[rng.choice(baskets)]
    on, off = rng.choice(SYS_RISK_ON), rng.choice(SYS_RISK_OFF)
    params = {"members": list(members), **params, "risk_on": on, "risk_off": off,
              "trend": rng.choice([0, 0, 100, 200]), "freq": rng.choice(["D", "W", "W", "M"])}
    return _idea(fam, list(members), on, off, params, ["vol_target"] if rng.random() < 0.2 else [])


def _sample_turbulence_regime(rng: random.Random) -> dict:
    off_q = rng.choice([0.7, 0.75, 0.8, 0.9])
    return _sys_idea(rng, "turbulence_regime", list(SYS_BASKETS), {
        "lookback": rng.choice([126, 252, 504, 756]), "smooth": rng.choice([1, 5, 10, 21, 42]),
        "rank_n": rng.choice([252, 504, 756]), "off_q": off_q,
        "on_q": round(off_q - rng.choice([0.0, 0.1, 0.2, 0.3]), 2)})


NEW_CATEGORIES["financial_turbulence"] = {
    "families": ["turbulence_regime"], "sprint": 24, "added": "2027-01-02",
    "summary": "Score every day by how unusual the moves of a group of ETFs were together (sizes AND the way they "
               "moved against each other) compared with the past 6 months to 3 years. When the score stays unusually "
               "high, wait in Treasuries, gold, staples, utilities or cash; go back to stocks, tech, small caps or "
               "2x/3x ETFs once it calms down.",
    "why": "turbulence catches broken relationships between assets that plain volatility misses, it tends to persist "
           "for weeks, and risky assets earn much less per unit of risk while it is high, so stepping aside after it "
           "appears can still help",
    "source": "Kritzman & Li, 'Skulls, Financial Turbulence, and Risk Management' (Financial Analysts Journal 2010)",
    "url": "https://rpc.cfainstitute.org/research/financial-analysts-journal/2010/skulls-financial-turbulence-and-risk-management"}
SAMPLERS["turbulence_regime"] = _sample_turbulence_regime


# --- Sprint 25: absorption ratio (how tightly markets are coupled) -------------------------------------------

def absorption_ratio(d, members, n: int, top: int) -> pd.Series:
    """Share of the members' total variance over the last n days explained by their `top` biggest principal
    components (1 = everything moves as one, fragile)."""
    _, cov = rolling_moments(d.close[list(members)].pct_change(), int(n))
    out = np.full(len(cov), np.nan)
    ok = np.isfinite(cov).all(axis=(1, 2))
    if ok.any():
        ev = np.linalg.eigvalsh(cov[ok])
        tot = ev.sum(axis=1)
        out[ok] = ev[:, -int(top):].sum(axis=1) / np.where(tot > 0, tot, np.nan)
    return pd.Series(out, index=d.close.index)


@family
def absorption_regime(d, members=tuple(SECTORS), n=252, top=2, fast=15, slow=252, enter=1.0, exit=-1.0,
                      risk_on="SPY", risk_off="IEF", trend=0, freq="W"):
    """Kritzman et al.: standardized shift = (fast average of the absorption ratio - slow average) / slow standard
    deviation. A jump above `enter` means risk is suddenly concentrated -> risk_off, until it falls to `exit`."""
    ar = absorption_ratio(d, members, n, top)
    sd = ar.rolling(int(slow), min_periods=int(slow)).std()
    shift = (ar.rolling(int(fast), min_periods=int(fast)).mean()
             - ar.rolling(int(slow), min_periods=int(slow)).mean()) / sd.where(sd > 1e-12)
    return _switch(d, _hysteresis(shift, float(enter), float(exit)), risk_on, risk_off, trend, freq)


def _sample_absorption_regime(rng: random.Random) -> dict:
    enter = rng.choice([0.5, 0.75, 1.0, 1.5])
    return _sys_idea(rng, "absorption_regime", [b for b in SYS_BASKETS if b != "stocks_bonds_gold"], {
        "n": rng.choice([63, 126, 252, 504]), "top": rng.choice([1, 1, 2]), "fast": rng.choice([5, 10, 15, 21]),
        "slow": rng.choice([126, 252, 504]), "enter": enter, "exit": rng.choice([-1.0, -0.5, 0.0, 0.5])})


NEW_CATEGORIES["market_fragility_absorption"] = {
    "families": ["absorption_regime"], "sprint": 25, "added": "2027-01-02",
    "summary": "Measure how much of the movement of sectors, countries or asset classes is explained by one or two "
               "common forces. When that share jumps compared with its own past year, wait in Treasuries, gold, "
               "staples, utilities or cash; when it drops back, return to stocks, tech, small caps or 2x/3x ETFs.",
    "why": "when risk sources are tightly coupled, a shock spreads through everything quickly, so the market is "
           "fragile even while prices still rise; the authors find most large US stock drawdowns were preceded by "
           "spikes in this ratio and that stocks did better after it fell sharply",
    "source": "Kritzman, Li, Page & Rigobon, 'Principal Components as a Measure of Systemic Risk' (Journal of "
              "Portfolio Management 2011)",
    "url": "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1633027"}
SAMPLERS["absorption_regime"] = _sample_absorption_regime


# --- Sprint 27: cross-sectional tail risk ---------------------------------------------------------------------

def hill_tail(d, members, n: int, q: float) -> pd.Series:
    """Kelly-Jiang tail risk at today's close: pool the members' daily returns over the last n days, take the
    worst `q` of them, and average ln(return / threshold) (the Hill estimator; higher = fatter crash tail)."""
    x = d.close[list(members)].pct_change().values
    n = int(n)
    out = np.full(len(x), np.nan)
    if len(x) < n:
        return pd.Series(out, index=d.close.index)
    win = np.lib.stride_tricks.sliding_window_view(x, n, axis=0).reshape(len(x) - n + 1, -1)
    ok = np.isfinite(win).all(axis=1)
    k = max(3, int(round(float(q) * win.shape[1])))
    if ok.any():
        worst = np.sort(np.partition(win[ok], k, axis=1)[:, :k + 1], axis=1)   # k worst + the threshold
        u = worst[:, k]
        val = np.full(len(u), np.nan)
        neg = u < 0
        val[neg] = np.log(worst[neg, :k] / u[neg, None]).mean(axis=1)
        out[np.flatnonzero(ok) + n - 1] = val
    return pd.Series(out, index=d.close.index)


@family
def tail_risk_regime(d, members=tuple(SECTORS), n=21, q=0.05, rank_n=504, mode="premium", cut=0.5, band=0.1,
                     risk_on="SPY", risk_off="IEF", trend=0, freq="M"):
    """Kelly & Jiang: high tail risk today predicts HIGH market returns (investors demand pay for crash risk).
    mode "premium" (the paper's sign): hold risk_on while tail risk ranks above cut + band of its last rank_n
    days, risk_off below cut - band. mode "avoid" is the opposite: step aside while tails are fat."""
    lam = hill_tail(d, members, n, q)
    rank = lam.rolling(int(rank_n), min_periods=int(rank_n) // 2).rank(pct=True)
    hi, lo = float(cut) + float(band), float(cut) - float(band)
    if mode == "premium":
        on = _hysteresis(-rank, -lo, -hi)
    else:
        on = _hysteresis(rank, hi, lo)
    return _switch(d, on, risk_on, risk_off, trend, freq)


def _sample_tail_risk_regime(rng: random.Random) -> dict:
    return _sys_idea(rng, "tail_risk_regime", ["sectors", "sectors", "assets", "world", "credit"], {
        "n": rng.choice([21, 42, 63]), "q": rng.choice([0.05, 0.1]), "rank_n": rng.choice([252, 504, 756]),
        "mode": rng.choice(["premium", "premium", "avoid"]), "cut": rng.choice([0.3, 0.4, 0.5, 0.6, 0.7]),
        "band": rng.choice([0.0, 0.1, 0.2])})


NEW_CATEGORIES["crash_tail_premium"] = {
    "families": ["tail_risk_regime"], "sprint": 27, "added": "2027-01-02",
    "summary": "Measure how extreme the worst daily drops across sectors, countries or asset classes have been over "
               "the last 1 to 3 months. Hold stocks, tech, small caps or 2x/3x ETFs while crash risk is high (the "
               "paper's finding) and wait in Treasuries, gold, staples, utilities or cash while it is low; some "
               "variants do the reverse.",
    "why": "investors want extra pay for holding stocks when crashes look likely, so expected returns rise with tail "
           "risk; Kelly and Jiang read that risk from the common shape of the worst daily returns and find it "
           "predicts market returns from one month to five years ahead",
    "source": "Kelly & Jiang, 'Tail Risk and Asset Prices' (Review of Financial Studies 2014)",
    "url": "https://www.nber.org/papers/w19375"}
SAMPLERS["tail_risk_regime"] = _sample_tail_risk_regime


# --- Sprint 28: coskewness (which ETFs fall hardest when the market is wild) ----------------------------------
COSKEW_UNIVERSES = {
    "sectors": SECTORS,
    "sectors_plus": SECTORS + ["SMH", "IWM", "QQQ"],
    "countries": ["SPY", "EWJ", "EWG", "EWU", "EWC", "EWA", "EWZ", "EWH", "EEM"],
    "assets": ["QQQ", "IWM", "EFA", "EEM", "TLT", "IEF", "GLD", "DBC", "LQD", "HYG", "VNQ"]}


def coskewness(d, members, market: str, n: int) -> pd.DataFrame:
    """Harvey-Siddique standardized coskewness over the last n days: E[e_i * m^2] / (sd(e_i) * var(m)), with e_i the
    member's residual from a regression on the market and m the demeaned market return."""
    r = d.close[list(members)].pct_change()
    m = d.close[market].pct_change()
    n = int(n)

    def avg(x):
        return x.rolling(n, min_periods=n).mean()

    mm, m2, m3 = avg(m), avg(m ** 2), avg(m ** 3)
    var = (m2 - mm ** 2).where(lambda v: v > 1e-14)
    skew3 = m3 - 3 * mm * m2 + 2 * mm ** 3
    out = {}
    for s in r.columns:
        a = r[s]
        am, aa, ab, abb = avg(a), avg(a ** 2), avg(a * m), avg(a * m ** 2)
        cov = ab - am * mm
        beta = cov / var
        co = abb - am * m2 - 2 * mm * ab + 2 * am * mm ** 2     # E[(a - am)(m - mm)^2]
        res = ((aa - am ** 2) - beta * cov).where(lambda v: v > 1e-12)
        out[s] = (co - beta * skew3) / (np.sqrt(res) * var)
    return pd.DataFrame(out, index=d.close.index)


@family
def coskewness_rotation(d, members=tuple(SECTORS), market="SPY", n=252, k=3, side="low", trend=200, mkt_trend=0,
                        safe="cash", freq="M"):
    """Hold the k members with the lowest coskewness (they do worst when the market is turbulent, so they must pay a
    premium) or, side "high", the k best crash hedges. trend > 0 drops holdings below their own trend-day average;
    mkt_trend > 0 drops all of them while the market is below its average. Dropped slots go to `safe`."""
    c = d.close
    score = coskewness(d, members, market, n)
    pick = _top_k(score, int(k), ascending=(side == "low"))
    ok = score.notna().sum(axis=1) >= int(k)
    hold = pick.copy()
    if trend:
        hold &= c[list(members)] >= _sma(c[list(members)], int(trend))
    if mkt_trend:
        hold = hold.mul(c[market] >= _sma(c[market], int(mkt_trend)), axis=0).astype(bool)
    w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
    w[list(members)] = hold.where(ok, False).astype(float) / int(k)
    if safe != "cash" and safe in w.columns:
        w[safe] += (1.0 - w[list(members)].sum(axis=1)).where(ok, 0.0).clip(lower=0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_coskewness_rotation(rng: random.Random) -> dict:
    members = COSKEW_UNIVERSES[rng.choice(list(COSKEW_UNIVERSES))]
    safe = rng.choice(["cash", "IEF", "SHY", "TLT", "GLD"])
    params = {"members": list(members), "market": "SPY", "n": rng.choice([63, 126, 252, 504]),
              "k": rng.choice([1, 2, 3, 4]), "side": rng.choice(["low", "low", "high"]),
              "trend": rng.choice([0, 100, 150, 200]), "mkt_trend": rng.choice([0, 0, 100, 200]), "safe": safe,
              "freq": rng.choice(["W", "M", "M"])}
    trade = list(dict.fromkeys(list(members) + ([safe] if safe != "cash" else [])))
    return {"family": "coskewness_rotation", "symbols": list(dict.fromkeys(list(members) + ["SPY"] + trade)),
            "trade_symbols": trade, "params": params, "overlays": ["vol_target"] if rng.random() < 0.25 else []}


NEW_CATEGORIES["coskewness_premium"] = {
    "families": ["coskewness_rotation"], "sprint": 28, "added": "2027-01-02",
    "summary": "Rank sectors, countries or asset classes by how they behave when the market makes big moves. Hold the "
               "1 to 4 that suffer most in wild markets (they have to pay more), or in some variants the best "
               "hedges, usually only while they are in an uptrend; the rest waits in bonds, gold or cash.",
    "why": "investors dislike assets that make a portfolio's crashes worse, so those assets must offer higher average "
           "returns; Harvey and Siddique find this coskewness premium in US stocks and that it explains part of "
           "momentum's profits, and a trend filter tries to avoid holding them in the crash itself",
    "source": "Harvey & Siddique, 'Conditional Skewness in Asset Pricing Tests' (Journal of Finance 2000)",
    "url": "https://people.duke.edu/~charvey/Research/Published_Papers/P56_Conditional_skewness_in.pdf"}
SAMPLERS["coskewness_rotation"] = _sample_coskewness_rotation


# --- Sprint 26: high-volume return premium (which ETF is suddenly getting attention) --------------------------

def volume_shock(d, members, n: int, base: int, measure: str) -> pd.DataFrame:
    """How unusual each member's volume over the last n days is against its own `base` days BEFORE those n days.
    "ratio": log(average volume now / average before); "zscore": the same gap in standard deviations of daily log
    volume, so that an ETF with naturally jumpy volume is not picked all the time."""
    n, base = int(n), int(base)
    lv = np.log(d.volume[list(members)].where(lambda v: v > 0))
    now = lv.rolling(n, min_periods=n).mean()
    prev = lv.shift(n).rolling(base, min_periods=int(base * 0.9))
    gap = now - prev.mean()
    if measure == "zscore":
        return gap / prev.std().where(lambda s: s > 1e-9)
    return gap


@family
def volume_premium_rotation(d, members=tuple(SECTORS), market="SPY", n=5, base=50, measure="ratio", relative=True,
                            k=3, side="high", move="any", trend=0, mkt_trend=0, safe="cash", freq="W"):
    """Gervais-Kaniel-Mingelgrin: hold the k members with the most unusual volume (side "low" = the quietest).
    relative: a "high" pick must also beat the market's own volume shock, a "low" pick must be under it.
    move "up"/"down" only accepts members whose price rose/fell over the same n days. trend / mkt_trend drop
    members below their own / the market's moving average. Empty slots go to `safe`."""
    c, m = d.close, list(members)
    score = volume_shock(d, m, n, base, measure)
    ok = score.notna().sum(axis=1) >= int(k)
    hold = _top_k(score, int(k), ascending=(side == "low"))
    if relative:
        mkt = volume_shock(d, [market], n, base, measure)[market]
        gap = score.sub(mkt, axis=0)
        hold &= (gap > 0) if side == "high" else (gap < 0)
    if move != "any":
        ret = c[m].pct_change(int(n), fill_method=None)
        hold &= (ret > 0) if move == "up" else (ret < 0)
    if trend:
        hold &= c[m] >= _sma(c[m], int(trend))
    if mkt_trend:
        hold = hold.mul(c[market] >= _sma(c[market], int(mkt_trend)), axis=0).astype(bool)
    w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
    w[m] = hold.where(ok, False).astype(float) / int(k)
    if safe != "cash" and safe in w.columns:
        w[safe] += (1.0 - w[m].sum(axis=1)).where(ok, 0.0).clip(lower=0.0)
    return _rebalance(w, freq) if freq != "D" else w


def _sample_volume_premium_rotation(rng: random.Random) -> dict:
    members = COSKEW_UNIVERSES[rng.choice(["sectors", "sectors", "sectors_plus", "countries", "assets"])]
    safe = rng.choice(["cash", "SPY", "QQQ", "IEF", "GLD"])      # SPY/QQQ: own the market until something stands out
    if safe in members:
        safe = "IEF" if "IEF" not in members else "cash"
    params = {"members": list(members), "market": "SPY", "n": rng.choice([1, 3, 5, 10, 21]),
              "base": rng.choice([50, 100, 250]), "measure": rng.choice(["ratio", "zscore"]),
              "relative": rng.choice([True, False]), "k": rng.choice([1, 2, 3, 4]),
              "side": rng.choice(["high", "high", "high", "low"]), "move": rng.choice(["any", "any", "up", "down"]),
              "trend": rng.choice([0, 100, 200]), "mkt_trend": rng.choice([0, 0, 100, 200]), "safe": safe,
              "freq": rng.choice(["D", "W", "W", "M"])}
    trade = list(dict.fromkeys(list(members) + ([safe] if safe != "cash" else [])))
    return {"family": "volume_premium_rotation", "symbols": list(dict.fromkeys(list(members) + ["SPY"] + trade)),
            "trade_symbols": trade, "params": params, "overlays": ["vol_target"] if rng.random() < 0.25 else []}


NEW_CATEGORIES["high_volume_return_premium"] = {
    "families": ["volume_premium_rotation"], "sprint": 26, "added": "2027-01-02",
    "summary": "Rank sectors, countries or asset classes by how unusual their trading volume is against their own "
               "past. Hold the 1 to 4 that suddenly trade much more than normal (some variants: the quietest), often "
               "only in an uptrend; empty slots sit in SPY, QQQ, bonds, gold or cash.",
    "why": "a burst of trading puts an asset in front of more investors, and since most people only buy what they "
           "notice, the extra attention brings new buyers over the next weeks; the authors find stocks with "
           "unusually high volume over a day or week go up over the following month",
    "source": "Gervais, Kaniel & Mingelgrin, 'The High-Volume Return Premium' (Journal of Finance 2001)",
    "url": "https://doi.org/10.1111/0022-1082.00349"}
SAMPLERS["volume_premium_rotation"] = _sample_volume_premium_rotation
