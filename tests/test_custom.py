"""Strategies built in the dashboard: rule parser, evaluator, positions, files."""
import numpy as np
import pandas as pd
import pytest

from autotrader import custom
from autotrader.custom import SpecError


def _data(market, syms=("SPY",)):
    return market.subset(list(syms))


def test_parser_rejects_unsafe_and_unknown():
    for bad in ["__import__('os')", "close[-1]", "close[1.5]", "foo(close)", "open.__class__", "close +", "1 ;2",
                "eval(close)", "request.security(close)", "close[x]", "rsi(close) < 30", "bb_upper(close, 20)"]:
        with pytest.raises(SpecError):
            custom.parse(bad)


def test_parser_accepts_pine_style():
    for ok in ["ta.crossover(ta.sma(close, 50), ta.sma(close, 200))", "rsi(close,2) < 10 and close > sma(close, 200)",
               "close > highest(high, 20)[1]", "not (close < open) || volume > 2 * sma(volume, 20)",
               "close > open ? true : false", "math.abs(change(close)) > atr(14)", "dayofweek == 2",
               "close > bb_upper(close, 20, 2)", "macd_hist(close, 12, 26, 9) > 0", "-1 < roc(close, 5)"]:
        custom.parse(ok)


def test_values_match_pandas(market):
    d = _data(market)
    c = d.close["SPY"]
    got = custom.evaluate("close > ta.sma(close, 20)", d)["SPY"]
    assert (got == (c > c.rolling(20).mean())).all()
    cross = custom.evaluate("crossover(close, sma(close, 10))", d)["SPY"]
    s = c.rolling(10).mean()
    assert (cross == ((c > s) & (c.shift(1) <= s.shift(1)))).all()
    lag = custom.evaluate("close[1] < close", d)["SPY"]
    assert (lag == (c.shift(1) < c)).all()


def test_no_lookahead(market):
    """Rules on truncated history give the same answers as on full history."""
    d = _data(market, ("SPY", "QQQ"))
    cut = d.close.index[-200]
    trunc = type(d)(*(getattr(d, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
    spec = custom.clean({"name": "t", "symbols": ["SPY", "QQQ"], "entry": "rsi(close, 2) < 15 and close > sma(close, 100)",
                         "exit": "close > highest(close, 5)[1] or crossunder(ema(close, 5), ema(close, 20))",
                         "stop_loss": 0.03, "max_bars": 10})
    cls = type("T", (custom.CustomStrategy,), {"spec": spec})
    full, part = cls().target(d).loc[:cut], cls().target(trunc)
    assert np.allclose(full.values, part.values)


def test_positions_logic():
    idx = pd.bdate_range("2024-01-01", periods=8)
    f = lambda xs: pd.DataFrame({"A": xs}, index=idx)  # noqa: E731
    close = f([100, 101, 102, 95, 96, 97, 98, 99.0])
    entry = f([1, 0, 0, 0, 1, 0, 0, 0]).astype(bool)
    exit_ = f([0, 0, 0, 0, 0, 0, 1, 0]).astype(bool)
    p = custom.positions(entry, exit_, None, None, close, stop_loss=0.05)
    # in on bar 0, stop hit at 95 (-5%), back in on bar 4, out on the exit at bar 6
    assert list(p["A"]) == [1, 1, 1, 0, 1, 1, 0, 0]
    # no exit rule = hold while entry is true; a short entry flips the long
    p2 = custom.positions(f([1, 1, 0, 0, 0, 0, 0, 0]).astype(bool), None, f([0, 0, 0, 0, 0, 0, 0, 0]).astype(bool), None, close)
    assert list(p2["A"]) == [1, 1, 0, 0, 0, 0, 0, 0]
    p3 = custom.positions(f([1, 0, 0, 0, 0, 0, 0, 0]).astype(bool), None, f([0, 0, 1, 0, 0, 0, 0, 0]).astype(bool),
                          f([0, 0, 0, 0, 1, 0, 0, 0]).astype(bool), close)
    assert list(p3["A"]) == [1, 0, -1, -1, 0, 0, 0, 0]


def test_clean_checks_settings():
    with pytest.raises(SpecError):
        custom.clean({"symbols": [], "entry": "close > open"})
    with pytest.raises(SpecError):
        custom.clean({"symbols": ["SPY"]})
    with pytest.raises(SpecError):
        custom.clean({"symbols": ["SPY"], "entry": "close > vwap"})          # intraday-only name on daily bars
    with pytest.raises(SpecError):
        custom.clean({"symbols": ["SPY; rm"], "entry": "close > open"})
    with pytest.raises(SpecError):
        custom.clean({"symbols": ["SPY"], "entry": "close > open", "size": 3})
    s = custom.clean({"name": "My RSI idea!", "symbols": "spy, qqq", "timeframe": "hourly",
                      "entry": "close > vwap", "built_from": "words"})
    assert s["name"] == "user_my_rsi_idea" and s["symbols"] == ["SPY", "QQQ"] and s["timeframe"] == "1h"
    assert s["flat_overnight"] is True and "plain words" in s["source"]


def test_intraday_rules_run_and_reset_each_session():
    spec = custom.check({"name": "orb", "symbols": ["SPY"], "timeframe": "15m",
                         "entry": "time_of_day >= 600 and close > session_open", "exit": "close < vwap"})
    data = custom._sample_data(["SPY"], "15m")
    w = type("B", (custom.CustomStrategy,), {"spec": spec})().target(data)
    first = data.close.index.normalize()
    starts = np.r_[True, first[1:] != first[:-1]]
    assert (w.values[starts] == 0).all()   # nothing carried into the open (entry needs 10:00+)


def test_add_writes_loadable_candidate(tmp_path, monkeypatch):
    import autotrader.config as C
    (tmp_path / "strategies" / "candidates").mkdir(parents=True)
    (tmp_path / "research").mkdir()
    (tmp_path / "research" / "log.jsonl").write_text("")
    monkeypatch.setattr(C, "STRATEGY_DIR", tmp_path / "strategies")
    monkeypatch.setattr(C, "ROOT", tmp_path)
    text = 'Some words\n```json\n{"name": "golden cross", "symbols": ["SPY"], "entry": "crossover(sma(close,50), sma(close,200))", "exit": "crossunder(sma(close,50), sma(close,200))"}\n```'
    out = custom.add(custom.spec_from_text(text))
    assert out["name"] == "user_golden_cross"
    out2 = custom.add(custom.spec_from_text(text))
    assert out2["name"] == "user_golden_cross_2"
    from autotrader.strategy import load_file
    s = load_file(tmp_path / out["file"])
    assert isinstance(s, custom.CustomStrategy) and s.symbols == ["SPY"]
    assert "user_golden_cross" in (tmp_path / "research" / "log.jsonl").read_text()
