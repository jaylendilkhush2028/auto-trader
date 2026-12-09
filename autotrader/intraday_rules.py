"""Published intraday rules, written once and reused across ETFs and bar sizes.

A candidate file just names a rule, its symbols, its bar size and the source's own settings:

    class S(IntradayRule):
        rule = "orb"; symbols = ["QQQ"]; timeframe = "5m"; params = {"range_minutes": 5}

`python -m autotrader intraday-seed` writes every entry in SEEDS that doesn't exist yet in any stage
into strategies/candidates/ and logs it in research/log.jsonl. All weights are decided at a bar's
close and filled at the next bar's open by the intraday engine (autotrader/intraday.py), with
intraday costs, so none of the rules below can see the future.
"""
from __future__ import annotations

import json
from datetime import date

import numpy as np
import pandas as pd

from . import intraday
from .strategy import MarketData, Strategy


def _ctx(data: MarketData):
    idx = data.close.index
    tod = intraday.minute_of_day(idx).values
    d = np.diff(tod)
    step = int(d[d > 0].min()) if (d > 0).any() else 30
    end = np.minimum(tod + step, 960)
    return idx, idx.normalize(), tod, step, end


def _by_day_cummax(mask: pd.DataFrame) -> pd.DataFrame:
    return mask.astype(int).groupby(mask.index.normalize()).cummax().astype(bool)


# ---------------------------------------------------------------- rules
def momentum_last(data: MarketData, p: dict) -> pd.DataFrame:
    """Gao, Han, Li & Zhou (JFE 2018): the move from yesterday's close to the end of the first
    interval predicts the final interval; trade it in that direction, flat at the close."""
    c = data.close
    idx, day, tod, step, end = _ctx(data)
    first = end == 570 + p.get("first_minutes", 30)
    fc = c[first]
    fc.index = fc.index.normalize()
    first_close = fc[~fc.index.duplicated()].reindex(day).set_axis(idx)
    sig = np.sign(first_close / intraday.prev_session_close(data) - 1)
    sig = sig.where((first_close / intraday.prev_session_close(data) - 1).abs() > p.get("min_move", 0.0), 0.0)
    # only after the first interval has closed: a long hold window (autogen variations) must not reach back into
    # bars before the signal exists, which would look ahead
    hold = (end >= 960 - p.get("hold_minutes", 30)) & (end < 960) & (end > 570 + p.get("first_minutes", 30))
    return sig.where(pd.Series(hold, index=idx), 0.0, axis=0).fillna(0.0)


def noise_area(data: MarketData, p: dict) -> pd.DataFrame:
    """Zarattini, Aziz & Barbon (2024): long above / short below the noise area around the open,
    VWAP trailing stop, volatility-targeted size (capped at 1x here), flat at the close."""
    n = p.get("lookback", 14)
    c = data.close
    idx, day, tod, step, end = _ctx(data)
    op = intraday.session_open(data)
    move = (c / op - 1).abs()
    sigma = move.groupby(tod).transform(lambda s: s.shift(1).rolling(n, min_periods=n).mean())
    pc = intraday.prev_session_close(data)
    upper = np.maximum(op, pc) * (1 + p.get("band_mult", 1.0) * sigma)
    lower = np.minimum(op, pc) * (1 - p.get("band_mult", 1.0) * sigma)
    vw = intraday.vwap(data)
    vol = intraday.daily_closes(data).pct_change().rolling(n, min_periods=n).std().shift(1)
    size = (p.get("vol_target", 0.02) / vol).clip(upper=1.0).reindex(day).set_axis(idx)
    last = intraday.last_bar_mask(idx)
    first_check = p.get("first_check", 600)
    out = pd.DataFrame(0.0, index=idx, columns=c.columns)
    newday = np.r_[True, day[1:] != day[:-1]]
    for sym in c.columns:
        cs, up, lo, vv = c[sym].values, upper[sym].values, lower[sym].values, vw[sym].values
        pos = np.zeros(len(cs))
        q = 0.0
        for i in range(len(cs)):
            if newday[i]:
                q = 0.0
            if last[i]:
                q = 0.0
            elif not (np.isnan(up[i]) or np.isnan(lo[i]) or end[i] < first_check):
                if cs[i] > up[i]:
                    q = 1.0
                elif cs[i] < lo[i]:
                    q = -1.0
                elif q > 0 and cs[i] < max(up[i], vv[i]):
                    q = 0.0
                elif q < 0 and cs[i] > min(lo[i], vv[i]):
                    q = 0.0
            pos[i] = q
        out[sym] = pos * size[sym].fillna(0.0).values
    return out


def orb(data: MarketData, p: dict) -> pd.DataFrame:
    """Zarattini & Aziz (2023) opening range breakout: trade in the direction of the opening range
    candle once it closes, stop at the far side of the range, flat at the close."""
    c, o, h, l = data.close, data.open, data.high, data.low
    idx, day, tod, step, end = _ctx(data)
    rng_end = 570 + p.get("range_minutes", 5)
    in_rng = pd.Series(end <= rng_end, index=idx)
    at_end = pd.Series(end == rng_end, index=idx)
    day_open = intraday.session_open(data)
    hi = h.where(in_rng, axis=0).groupby(day).transform("max")
    lo = l.where(in_rng, axis=0).groupby(day).transform("min")
    rc = c.where(at_end, axis=0).groupby(day).transform("max")       # close at the end of the range
    direction = np.sign(rc - day_open).fillna(0.0)
    after = pd.Series(end >= rng_end, index=idx)
    stop = ((direction > 0) & (c < lo)) | ((direction < 0) & (c > hi))
    stop = stop.where(after, False, axis=0)
    stopped = _by_day_cummax(stop) if p.get("stop", True) else stop & False
    w = direction.where(after, 0.0, axis=0).where(~stopped, 0.0)
    return w.fillna(0.0)


def periodicity(data: MarketData, p: dict) -> pd.DataFrame:
    """Heston, Korajczyk & Sadka (JF 2010): a half-hour's return tends to repeat at the same time of
    day on later days. Hold the next bar in the direction of its average over the last N days,
    only when that average beats a cost hurdle."""
    n, hurdle = p.get("lookback", 40), p.get("min_edge_bps", 3.0) / 1e4
    c, o = data.close, data.open
    idx, day, tod, step, end = _ctx(data)
    r = (c / o - 1)
    out = pd.DataFrame(0.0, index=idx, columns=c.columns)
    nxt = tod + step
    for sym in c.columns:
        R = pd.DataFrame({"d": day, "t": tod, "r": r[sym].values}).pivot_table(index="d", columns="t", values="r")
        M = R.rolling(n, min_periods=n).mean().shift(1)     # days before today only
        Ms = M.stack()
        vals = Ms.reindex(pd.MultiIndex.from_arrays([day, nxt])).values
        sig = np.where(np.abs(vals) > hurdle, np.sign(vals), 0.0)
        out[sym] = np.nan_to_num(sig)
    return out


def overnight_hold(data: MarketData, p: dict) -> pd.DataFrame:
    """Cliff, Cooper & Gulen (2008); Lou, Polk & Skouras (JFE 2019): US equity gains have come
    overnight. Buy for the last bar of the day and sell at the next open (flat_overnight = False)."""
    idx = data.close.index
    last = intraday.last_bar_mask(idx)
    before_last = np.r_[last[1:], False]
    return pd.DataFrame(np.repeat(before_last[:, None].astype(float), data.close.shape[1], axis=1),
                        index=idx, columns=data.close.columns)


def gap_fade(data: MarketData, p: dict) -> pd.DataFrame:
    """Opening-gap trade (Caporale & Plastun 2017): after the first bar, trade against (direction -1)
    or with (+1) an opening gap larger than min_gap until the gap fills or the day ends."""
    c = data.close
    idx, day, tod, step, end = _ctx(data)
    pc = intraday.prev_session_close(data)
    gap = intraday.session_open(data) / pc - 1
    big = gap.abs() > p.get("min_gap", 0.003)
    filled = _by_day_cummax(np.sign(gap) * (c - pc) <= 0)
    w = p.get("direction", -1) * np.sign(gap) * big * (~filled)
    return w.fillna(0.0)


def vwap_trend(data: MarketData, p: dict) -> pd.DataFrame:
    """Zarattini & Aziz (2023): long above session VWAP, short below, flat at the close."""
    c = data.close
    vw = intraday.vwap(data)
    k = c.groupby(c.index.normalize()).cumcount()
    w = (c > vw).astype(float) - (c < vw).astype(float)
    if p.get("long_only"):
        w = w.clip(lower=0)
    return w.where(pd.Series(k.values >= p.get("skip_first_bars", 1), index=c.index), 0.0, axis=0)


RULES = {"momentum_last": momentum_last, "noise_area": noise_area, "orb": orb, "periodicity": periodicity,
         "overnight_hold": overnight_hold, "gap_fade": gap_fade, "vwap_trend": vwap_trend}

INFO = {
    "momentum_last": ("Market intraday momentum: the first interval's move (from yesterday's close) sets the "
                      "direction for the final interval; flat at the close.",
                      "Gao, Han, Li & Zhou, 'Market Intraday Momentum', JFE 2018; Baltussen, Da, Lammers & Martens, "
                      "'Hedging demand and market intraday momentum', JFE 2021 (16 markets, dealer gamma hedging)",
                      "https://www3.nd.edu/~zda/intramom.pdf"),
    "noise_area": ("Noise-area breakout: long above / short below the average move from the open at that time of "
                   "day, VWAP trailing stop, 2% vol target capped at 1x, flat at the close.",
                   "Zarattini, Aziz & Barbon, 'Beat the Market: An Effective Intraday Momentum Strategy for SPY', "
                   "SFI RP 24-97 (2024)", "https://ideas.repec.org/p/chf/rpseri/rp2497.html"),
    "orb": ("Opening range breakout: trade the direction of the opening range candle, stop at the far side of "
            "the range, flat at the close.",
            "Zarattini & Aziz, 'Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits "
            "from Opening Range Breakout (ORB) Day Trading Strategy', SSRN 4416622 (2023)",
            "https://papers.ssrn.com/abstract=4416622"),
    "periodicity": ("Intraday periodicity: hold each half hour in the direction of the same half hour's average "
                    "return over the last 40 days, only when it beats a 3 bp cost hurdle.",
                    "Heston, Korajczyk & Sadka, 'Intraday Patterns in the Cross-section of Stock Returns', "
                    "Journal of Finance 65(4), 2010", "https://doi.org/10.1111/j.1540-6261.2010.01573.x"),
    "overnight_hold": ("Overnight drift: buy for the last bar of the day, sell at the next open.",
                       "Cliff, Cooper & Gulen, 'Return Differences between Trading and Non-trading Hours' (2008); "
                       "Lou, Polk & Skouras, 'A tug of war: Overnight versus intraday expected returns', JFE 2019",
                       "https://doi.org/10.1016/j.jfineco.2019.03.011"),
    "gap_fade": ("Opening gap: after the first bar, trade against an opening gap above the threshold until it fills "
                 "or the day ends.",
                 "Caporale & Plastun, 'Price gaps: Another market anomaly?', Investment Analysts Journal 46(4), 2017",
                 "https://doi.org/10.1080/10293523.2017.1333563"),
    "vwap_trend": ("VWAP trend: long above session VWAP, short below, flat at the close.",
                   "Zarattini & Aziz, 'Volume Weighted Average Price (VWAP): The Holy Grail for Day Trading Systems', "
                   "SSRN 2023",
                   "https://concretumgroup.com/volume-weighted-average-price-vwap-the-holy-grail-for-day-trading-systems/"),
}


class IntradayRule(Strategy):
    """Base class for generated intraday candidates."""
    rule: str = ""
    timeframe = "30m"

    @property
    def family(self) -> str:          # one forward-test slot per rule (backlog.idea_key)
        return "intraday_" + self.rule

    def weights(self, data: MarketData) -> pd.DataFrame:
        return RULES[self.rule](data, self.params or {})


# ---------------------------------------------------------------- seeds
def _s(rule, sym, tf, **params):
    flat = rule != "overnight_hold"
    tag = "_".join(f"{v}" for v in params.values() if not isinstance(v, bool))
    name = f"id_{rule}_{sym.lower()}_{tf}" + (f"_{tag}".replace("-", "m").replace(".", "p") if tag else "")
    return {"name": name, "rule": rule, "symbols": [sym], "timeframe": tf, "params": params,
            "flat_overnight": flat}


SEEDS = (
    [_s("momentum_last", s, "30m", first_minutes=30, hold_minutes=30) for s in ("SPY", "QQQ", "IWM", "DIA")]
    + [_s("momentum_last", s, "1h", first_minutes=60, hold_minutes=30) for s in ("QQQ", "IWM", "DIA")]
    + [_s("noise_area", s, "30m") for s in ("QQQ", "IWM", "DIA")]
    + [_s("noise_area", s, "1h", first_check=630) for s in ("SPY", "QQQ")]
    + [_s("orb", s, "5m", range_minutes=5) for s in ("SPY", "QQQ")]
    + [_s("orb", s, "15m", range_minutes=15) for s in ("SPY", "QQQ")]
    + [_s("orb", s, "30m", range_minutes=30) for s in ("SPY", "QQQ", "IWM")]
    + [_s("periodicity", s, "30m", lookback=40) for s in ("SPY", "QQQ", "IWM")]
    + [_s("overnight_hold", s, "30m") for s in ("SPY", "QQQ", "IWM", "DIA")]
    + [_s("gap_fade", s, "15m", min_gap=0.003, direction=-1) for s in ("SPY", "QQQ", "IWM")]
    + [_s("vwap_trend", "SPY", "5m"), _s("vwap_trend", "QQQ", "15m")]
)

TEMPLATE = '''"""Generated by `python -m autotrader intraday-seed` from autotrader/intraday_rules.py SEEDS."""
from autotrader.intraday_rules import IntradayRule


class Seed(IntradayRule):
    rule = {rule!r}
    symbols = {symbols!r}
    timeframe = {timeframe!r}
    flat_overnight = {flat_overnight!r}
    params = {params!r}
    description = {description!r}
    source = {source!r}
    url = {url!r}
'''


def seed(write_log: bool = True) -> list[str]:
    from .config import ROOT, STAGES, STRATEGY_DIR
    made = []
    for e in SEEDS:
        if any((STRATEGY_DIR / st / f"{e['name']}.py").exists() for st in STAGES):
            continue
        desc, src, url = INFO[e["rule"]]
        (STRATEGY_DIR / "candidates" / f"{e['name']}.py").write_text(
            TEMPLATE.format(**e, description=desc, source=src, url=url))
        made.append(e["name"])
        if write_log:
            with open(ROOT / "research" / "log.jsonl", "a") as fh:
                fh.write(json.dumps({"date": date.today().isoformat(), "name": e["name"],
                                     "summary": f"{desc} ({', '.join(e['symbols'])}, {e['timeframe']} bars)",
                                     "source": src, "url": url, "status": "queued for testing",
                                     "timeframe": e["timeframe"], "family": "intraday_" + e["rule"]}) + "\n")
    return made


# session rules (Silver Bullet, Judas swing, Power of Three, previous-day high/low, volatility breakout,
# VWAP bands, Market/Volume Profile) and every price-action rule as "pa_<name>" (2026-12-09)
from .intraday_rules_extra import register as _register_extra  # noqa: E402

_register_extra(RULES, INFO)


# ---------------------------------------------------------------- core + intraday overlay (2026-12-09)
def core_overlay(data: MarketData, p: dict) -> pd.DataFrame:
    """Daily core + intraday tilt. Flat-at-the-close intraday rules sit in cash overnight and most of the day, so
    after costs none could beat buy-and-hold (best hourly: Sharpe ~0.3, +10-17% vs SPY +350% since 2016). Here a
    core position is held overnight (`core` of capital, only while yesterday's close is above its `trend_days`
    SMA when trend_days > 0, the Faber 2007 / Gayed-Bilello 2016 trend filter), and an intraday rule (`signal`,
    `signal_params`) adds `tilt` of capital when it is long (and, unless long_only, cuts `tilt` when it is short).
    Gross stays <= 1. Run with flat_overnight False. Everything uses closes of finished bars/sessions only."""
    sig_fn = RULES[p["signal"]]
    sig = np.sign(sig_fn(data, dict(p.get("signal_params") or {})).reindex(data.close.index).fillna(0.0))
    if p.get("long_only", True):
        sig = sig.clip(lower=0.0)
    core_w, tilt = float(p.get("core", 0.7)), float(p.get("tilt", 1 - float(p.get("core", 0.7))))
    n = int(p.get("trend_days", 200))
    key = intraday.session_dates(data.close.index)
    dc = intraday.daily_closes(data)
    on = (dc > dc.rolling(n).mean()).astype(float).shift(1) if n > 0 else pd.DataFrame(1.0, index=dc.index, columns=dc.columns)
    core = on.fillna(0.0).reindex(key).set_axis(data.close.index) * core_w
    w = (core + tilt * sig).clip(-1.0, 1.0)
    gross = w.abs().sum(axis=1)
    return w.div(gross.where(gross > 1, 1.0), axis=0).fillna(0.0)


RULES["core_overlay"] = core_overlay
INFO["core_overlay"] = (
    "Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is "
    "on) and add to it during the day when a published intraday rule is long.",
    "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; "
    "Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP",
    "https://papers.ssrn.com/abstract=962461")
