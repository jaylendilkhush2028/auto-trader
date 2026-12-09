"""Price-action / smart-money / indicator rules (autotrader/price_action.py) and the new intraday session rules."""
import numpy as np
import pandas as pd
import pytest

from autotrader import intraday, price_action as pa
from autotrader.families import compute
from autotrader.intraday_rules import RULES, IntradayRule
from autotrader.intraday_rules_extra import PA_INTRADAY, SESSION_RULES, _value_area
from autotrader.strategy import MarketData


def realistic(symbols, n=2500, seed=5):
    """Daily bars with real bodies and gaps (open != midpoint) so candle/zone rules can fire."""
    rng = np.random.default_rng(seed)
    idx = pd.bdate_range("2012-01-02", periods=n)
    out = {}
    for s in symbols:
        r = rng.standard_t(4, n) * 0.008 + 0.0003
        c = 100 * np.exp(np.cumsum(r))
        o = np.r_[100, c[:-1]] * np.exp(rng.normal(0, 0.003, n))
        hi = np.maximum(o, c) * np.exp(np.abs(rng.normal(0, 0.005, n)))
        lo = np.minimum(o, c) * np.exp(-np.abs(rng.normal(0, 0.005, n)))
        out[s] = pd.DataFrame({"open": o, "high": hi, "low": lo, "close": c, "volume": rng.lognormal(14, 0.4, n)},
                              index=idx)
    return MarketData.from_bars(out)


SYMS = ["SPY", "QQQ", "XLK", "XLF", "XLE", "IWM"]
CASES = ([(f, ["SPY", "QQQ"], {}) for f in pa.PA_RULES]
         + [(f, ["SPY"], {"short": True}) for f in pa.PA_RULES if f != "grid_ladder"]
         + [("order_block", ["SPY"], {"require_fvg": True}), ("structure_block", ["SPY"], {"kind": "mitigation"}),
            ("structure_block", ["SPY"], {"require_fvg": True}), ("trendline", ["SPY"], {"mode": "bounce"}),
            ("market_structure", ["SPY"], {"mode": "bos"}), ("candle_pattern", ["SPY"], {"pattern": "hammer"}),
            ("candle_pattern", ["SPY"], {"pattern": "inside_break"}), ("candle_pattern", ["SPY"], {"pattern": "morning_star"}),
            ("liquidity_sweep", ["SPY"], {"exit": "rr", "confirm": True}),
            ("stat_arb_residual", SYMS, {}), ("stat_arb_residual", SYMS, {"short": True, "hedge": False}),
            ("pairs_ols", ["XLK", "QQQ"], {"a": "XLK", "b": "QQQ"}),
            ("pairs_ols", ["XLK", "QQQ"], {"a": "XLK", "b": "QQQ", "long_only": True}),
            ("macro_announcement", ["SPY"], {}), ("macro_announcement", ["SPY"], {"pre": 1, "events": ["fomc"]})])


@pytest.fixture(scope="module")
def daily():
    m = realistic(SYMS)
    cut = m.close.index[-300]
    return m, MarketData(*(getattr(m, f).loc[:cut] for f in ("open", "high", "low", "close", "volume"))), cut


@pytest.mark.parametrize("fam,syms,params", CASES, ids=[f"{c[0]}-{c[2]}" for c in CASES])
def test_daily_rule_no_lookahead_and_capped(daily, fam, syms, params):
    m, trunc, cut = daily
    full = compute(m, fam, syms, params, [])
    part = compute(trunc, fam, syms, params, [])
    assert np.allclose(full.loc[:cut].iloc[:-1].values, part.iloc[:-1].values), "looks ahead"
    assert (full.abs().sum(axis=1) <= 1 + 1e-9).all()
    if not (fam == "order_block" and params.get("require_fvg")):     # a rare confluence; may not occur here
        assert (full.diff().abs().sum(axis=1) > 0).sum() > 0, "never trades"


def test_swing_points_are_only_known_k_bars_later():
    idx = pd.bdate_range("2020-01-01", periods=11)
    h = pd.DataFrame({"X": [1, 2, 3, 9, 3, 2, 1, 2, 3, 4, 5]}, index=idx, dtype=float)
    d = MarketData(h, h, h - 0.5, h, h * 0 + 1)
    sw = pa.swings(d, k=2)
    # the high of 9 is at bar 3; with k=2 it is confirmed at bar 5, not before
    assert np.isnan(sw["h1"]["X"].iloc[4]) and sw["h1"]["X"].iloc[5] == 9 and sw["h1i"]["X"].iloc[5] == 3


def test_bullish_fvg_definition():
    idx = pd.bdate_range("2020-01-01", periods=3)
    hi = pd.DataFrame({"X": [10.0, 12.0, 14.0]}, index=idx)
    lo = pd.DataFrame({"X": [9.0, 10.5, 11.0]}, index=idx)
    d = MarketData(lo, hi, lo, hi, hi * 0 + 1)
    f, bot, top = pa._bullish_fvg(d, 0.0)
    assert f["X"].iloc[2] and bot["X"].iloc[2] == 10.0 and top["X"].iloc[2] == 11.0


def test_regression_channel_matches_polyfit(daily):
    m, _, _ = daily
    y, n, i = m.close["SPY"], 50, 1500
    seg = y.iloc[i - n + 1:i + 1].values
    b, a = np.polyfit(np.arange(n), seg, 1)
    u = np.arange(n) - (n - 1) / 2
    assert np.isclose(np.convolve(y.values, u[::-1], "valid")[i - n + 1] / (u * u).sum(), b)


def test_nfp_dates_follow_bls_schedule():
    got = set(pa.nfp_dates("2023-01-01", "2025-12-31").strftime("%Y-%m-%d"))
    for real in ("2023-02-03", "2023-04-07", "2024-01-05", "2024-11-01", "2024-12-06", "2025-01-10", "2025-07-03"):
        assert real in got, real


def test_value_area_holds_seventy_percent():
    lo = np.array([100, 100, 101, 101, 101, 102, 104.0])
    hi = lo + 0.5
    val, poc, vah = _value_area(lo, hi, np.ones(len(lo)), 9, 0.7)
    assert val <= 101 <= poc <= vah and vah < 104.5


def test_grid_never_exceeds_one_and_sells_on_the_way_up():
    idx = pd.bdate_range("2020-01-01", periods=60)
    c = pd.DataFrame({"X": np.r_[np.full(20, 100.0), np.linspace(100, 90, 10), np.linspace(90, 101, 30)]}, index=idx)
    d = MarketData(c, c, c, c, c * 0 + 1)
    w = compute(d, "grid_ladder", ["X"], {"n": 20, "step": 0.02, "levels": 5}, [])["X"]
    assert w.max() <= 1 and w.iloc[29] >= 0.8 and w.iloc[-1] == 0


# ---------------------------------------------------------------- intraday
def synthetic_bars(tf, days=60, seed=7):
    from tests.test_intraday import synthetic_intraday
    return MarketData.from_bars(synthetic_intraday(["SPY"], tf, start="2024-03-01",
                                                   end=str((pd.Timestamp("2024-03-01") + pd.Timedelta(days=days)).date()),
                                                   seed=seed))


ICASES = ([(r, {}) for r in SESSION_RULES]
          + [("value_area", {"kind": "volume", "mode": "acceptance"}), ("pdhl", {"mode": "sweep"}),
             ("vwap_bands", {"mode": "break"}), ("silver_bullet", {"sweep": "prev_day"})]
          + [(r, {"short": True}) for r in PA_INTRADAY if r != "pa_grid_ladder"] + [("pa_grid_ladder", {"step": 0.002})])


@pytest.mark.parametrize("rule,params", ICASES, ids=[f"{c[0]}-{c[1]}" for c in ICASES])
def test_intraday_rule_no_lookahead_flat_at_close(rule, params):
    assert rule in RULES
    data = synthetic_bars("5m")
    cut = data.close.index[-400]
    trunc = MarketData(*(getattr(data, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
    s = type("S", (IntradayRule,), {"rule": rule, "symbols": ["SPY"], "timeframe": "5m", "params": params})()
    full, part = intraday.intraday_target(s, data), intraday.intraday_target(s, trunc)
    assert np.allclose(full.loc[:cut].iloc[:-1].values, part.iloc[:-1].values), "looks ahead"
    assert (full.abs().sum(axis=1) <= 1 + 1e-9).all()
    assert (full[intraday.last_bar_mask(full.index)].abs().sum(axis=1) == 0).all()


def test_silver_bullet_only_enters_inside_its_window():
    data = synthetic_bars("5m", days=120)
    s = type("S", (IntradayRule,), {"rule": "silver_bullet", "symbols": ["SPY"], "timeframe": "5m", "params": {}})()
    w = intraday.intraday_target(s, data)["SPY"]
    new = w[(w != 0) & (w.shift(1).fillna(0) == 0)]
    ends = new.index.hour * 60 + new.index.minute + 5
    assert len(new) > 0 and ends.min() > 600 and ends.max() <= 660
