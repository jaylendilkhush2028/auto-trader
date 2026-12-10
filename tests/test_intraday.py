"""Intraday timeframe: engine maths, no look-ahead, full test battery and the live runner."""
import numpy as np
import pandas as pd
import pytest

from autotrader import intraday, intraday_live, ledger
from autotrader.indicators import nyse_holidays
from autotrader.pipeline import test_strategy as run_battery
from autotrader.regime import classify
from autotrader.strategy import MarketData, Strategy, discover


def synthetic_intraday(symbols, tf, start="2023-01-03", end="2024-12-31", seed=3):
    """Regular-hours bars with overnight gaps, in New York time."""
    rng = np.random.default_rng(seed)
    step = intraday.MINUTES[tf]
    days = pd.bdate_range(start, end)
    days = days[~days.isin(nyse_holidays("2022", "2025"))]
    starts = list(range(570, 960, step))
    idx = pd.DatetimeIndex([d + pd.Timedelta(minutes=m) for d in days for m in starts])
    n, per = len(idx), len(starts)
    out = {}
    for k, s in enumerate(symbols):
        sd = 0.01 / np.sqrt(per)
        r = rng.normal(0.00002, sd, n)
        first = np.arange(n) % per == 0
        gap = np.where(first, rng.normal(0, 0.004, n), rng.normal(0, sd / 5, n))
        close = 100 * np.exp(np.cumsum(r + gap))
        op = close / np.exp(r)
        hi = np.maximum(op, close) * (1 + np.abs(rng.normal(0, sd / 2, n)))
        lo = np.minimum(op, close) * (1 - np.abs(rng.normal(0, sd / 2, n)))
        out[s] = pd.DataFrame({"open": op, "high": hi, "low": lo, "close": close,
                               "volume": rng.integers(1e5, 1e6, n).astype(float)}, index=idx)
    return out


def intraday_strategies():
    """Hand-written / seeded intraday strategies. Generated backlog ideas are checked by
    test_backlog_intraday_ideas below (a sample, plus everything waiting to be tested)."""
    return [s for _, s in discover() if intraday.is_intraday(s) and not hasattr(s, "backlog_id")]


def _backlog_intraday_sample():
    from autotrader import backlog
    es = [e for e in backlog.load() if e.get("timeframe")]
    testing = [e for e in es if e.get("status") == "testing"]
    other = [e for e in es if e.get("status") != "testing"]
    pick = testing + other[:: max(1, len(other) // 150)]
    return pick[:400]


def test_backlog_intraday_ideas(markets, tmp_path):
    """Generated intraday ideas: no look-ahead, within 1x, flat at the close, and the candidate file matches."""
    from autotrader import backlog
    from autotrader.strategy import load_file
    for e in _backlog_intraday_sample():
        s = backlog.make_strategy(e)
        data = markets(s.timeframe, s.symbols)
        cut = data.close.index[-400]
        trunc = MarketData(*(getattr(data, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
        full = intraday.intraday_target(s, data)
        part = intraday.intraday_target(s, trunc)
        assert np.allclose(full.loc[:cut].iloc[:-1].values, part.iloc[:-1].values), f"{e['name']} looks ahead"
        assert (full.abs().sum(axis=1) <= 1 + 1e-9).all(), e["name"]
        if s.flat_overnight:
            assert (full[intraday.last_bar_mask(full.index)].abs().sum(axis=1) == 0).all(), e["name"]
    e = _backlog_intraday_sample()[0]
    p = tmp_path / f"{e['name']}.py"
    p.write_text(backlog.candidate_source({"id": 1, **e}))
    f = load_file(p)
    assert (f.rule, f.timeframe, f.symbols, f.params) == (e["rule"], e["timeframe"], e["symbols"], e["params"])


@pytest.fixture(scope="module")
def markets():
    cache = {}

    def get(tf, symbols):
        key = (tf, tuple(sorted(symbols)))
        if key not in cache:
            cache[key] = MarketData.from_bars(synthetic_intraday(sorted(symbols), tf))
        return cache[key]
    return get


class Hold(Strategy):
    symbols = ["SPY"]
    timeframe = "30m"
    flat_overnight = False

    def weights(self, data):
        return pd.DataFrame(1.0, index=data.close.index, columns=data.close.columns)


class HoldDay(Hold):
    flat_overnight = True


def test_there_are_intraday_strategies():
    tfs = {intraday.timeframe_of(s) for s in intraday_strategies()}
    assert {"1h", "30m", "5m"} <= tfs


def test_buy_and_hold_matches_close_to_close(markets):
    data = markets("30m", ["SPY"])
    sim = intraday.simulate(Hold(), data, cost_mult=0.0)
    c = data.close["SPY"]
    # from the second bar's open on, P&L = close-to-close returns (gap + intrabar) exactly, up to the
    # small cross term of the additive split
    got = (1 + sim["gross"].iloc[2:]).prod()
    want = c.iloc[-1] / c.iloc[1]
    assert abs(got / want - 1) < 0.02


def test_flat_overnight_never_earns_the_gap(markets):
    data = markets("30m", ["SPY"])
    sim = intraday.simulate(HoldDay(), data, cost_mult=0.0)
    first = intraday.first_bar_mask(data.close.index)
    assert np.allclose(sim["gross"][first], 0.0)          # flat over the gap and during the first bar
    last = intraday.last_bar_mask(data.close.index)
    assert sim["turnover"][last].gt(0.99).all()           # MOC exit every day


def test_costs_bite_and_stress(markets):
    data = markets("30m", ["SPY"])
    a = intraday.simulate(HoldDay(), data, cost_mult=0.0)["net"].sum()
    b = intraday.simulate(HoldDay(), data, cost_mult=1.0)["net"].sum()
    c = intraday.simulate(HoldDay(), data, cost_mult=2.0)["net"].sum()
    assert a > b > c
    assert intraday.cost_bps("XLE") > intraday.cost_bps("SPY") > 0


def test_daily_aggregation_and_sharpe(markets):
    data = markets("30m", ["SPY"])
    res = intraday.run(HoldDay(), data)
    sessions = data.close.index.normalize().unique()
    assert len(res.returns) == len(sessions)
    assert res.stats["timeframe"] == "30m"
    assert res.stats["years"] == pytest.approx(len(sessions) / 252, abs=0.01)
    r = res.returns
    assert res.stats["sharpe"] == pytest.approx(np.sqrt(252) * r.mean() / r.std())


def test_hourly_resample_anchors_at_930():
    raw = synthetic_intraday(["SPY"], "30m", "2024-03-04", "2024-03-08")["SPY"]
    h = intraday.resample_session(raw, "1h")
    mins = sorted(set(h.index.hour * 60 + h.index.minute))
    assert mins == [570, 630, 690, 750, 810, 870, 930]
    day = h.loc["2024-03-04"]
    assert day["close"].iloc[-1] == raw.loc["2024-03-04", "close"].iloc[-1]


def test_no_lookahead_intraday(markets):
    for s in intraday_strategies():
        data = markets(intraday.timeframe_of(s), s.symbols)
        cut = data.close.index[-400]
        trunc = MarketData(*(getattr(data, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
        full = intraday.intraday_target(s, data).loc[:cut]
        part = intraday.intraday_target(s, trunc)
        assert np.allclose(full.iloc[:-1].values, part.iloc[:-1].values), f"{s.name} looks ahead"


def test_leverage_and_flat_at_close(markets):
    for s in intraday_strategies():
        data = markets(intraday.timeframe_of(s), s.symbols)
        w = intraday.intraday_target(s, data)
        assert (w.abs().sum(axis=1) <= 1 + 1e-9).all(), s.name
        assert (w[intraday.last_bar_mask(w.index)].abs().sum(axis=1) == 0).all(), s.name
        assert (w.abs().sum(axis=1) > 0).mean() > 0.001, f"{s.name} never trades"


def test_full_battery_intraday(markets, tmp_path, monkeypatch):
    from tests.conftest import synthetic
    monkeypatch.setattr("autotrader.state.RESULTS_DIR", tmp_path)
    monkeypatch.setattr("autotrader.state.STATE_DIR", tmp_path)
    monkeypatch.setattr(intraday, "load_market",
                        lambda s: markets(intraday.timeframe_of(s), s.symbols))
    daily = MarketData.from_bars(synthetic(["SPY", "QQQ"]))
    reg = classify(daily.close["SPY"])
    for s in intraday_strategies():
        out = run_battery(s, daily, reg)
        assert set(out["tests"]) == {"backtest", "monte_carlo", "black_day", "market"}, out.get("reasons")
        assert out["backtest"]["timeframe"] == intraday.timeframe_of(s)
        assert "sharpe_2x_costs" in out["backtest"]
        # two synthetic years can't meet the 5-year minimum: the rule is not loosened for intraday
        assert any("years of history" in r for r in out["reasons"])


def test_live_runner_trades_and_flattens(markets, tmp_path, monkeypatch):
    monkeypatch.setattr("autotrader.state.STATE_DIR", tmp_path)
    s = [x for x in intraday_strategies() if x.name == "vwap_trend_qqq_5m"][0]
    monkeypatch.setattr(intraday_live, "strategies", lambda: [("forward_test", s)])
    data = synthetic_intraday(["QQQ"], "5m", "2024-11-01", "2024-12-31")
    bars_fn = lambda syms, tf: {k: v for k, v in data.items() if k in syms}
    day = pd.Timestamp("2024-12-30")
    seen = False
    for minute in range(600, 960, 30):
        intraday_live.run_once(day + pd.Timedelta(minutes=minute, seconds=30), bars_fn)
        sl = ledger.load(ledger.INTRADAY_FILE)["sleeves"][s.name]
        seen |= bool(sl["positions"])
    assert seen, "never held a position during the session"
    intraday_live.run_once(day + pd.Timedelta(minutes=962), bars_fn)
    sl = ledger.load(ledger.INTRADAY_FILE)["sleeves"][s.name]
    assert sl["positions"] == {}                          # flat after the close
    assert ledger.stats(sl)["days"] == 1
    assert sl["cash"] != 100000                           # paid costs / made or lost money


def test_short_history_waits_only_if_profitable_and_no_keys(monkeypatch):
    from autotrader import pipeline
    monkeypatch.setattr("autotrader.config.has_alpaca_keys", lambda: False)
    short = ["Backtest: only 0.2 years of history (< 5)", "Backtest: 42 trades < 100"]
    assert pipeline._short_intraday_history({"reasons": short, "backtest": {"total_return": 0.05}})
    assert not pipeline._short_intraday_history({"reasons": short, "backtest": {"total_return": -0.1}})
    assert not pipeline._short_intraday_history({"reasons": ["Backtest: Sharpe 0.5 < 1.0"],
                                                 "backtest": {"total_return": 0.05}})
    monkeypatch.setattr("autotrader.config.has_alpaca_keys", lambda: True)
    assert not pipeline._short_intraday_history({"reasons": short, "backtest": {"total_return": 0.05}})


def test_alpaca_backfills_once_over_a_yahoo_cache(tmp_path, monkeypatch):
    monkeypatch.setattr(intraday, "ROOT", tmp_path)
    monkeypatch.setattr(intraday, "has_alpaca_keys", lambda: True)
    full = synthetic_intraday(["SPY"], "30m", "2023-01-03", "2024-12-31")["SPY"]
    full.tail(200).to_csv(intraday._cache_path("SPY", "30m"))     # short Yahoo-style cache
    calls = []

    def fake(syms, tf, start, end=None, feed="sip"):
        calls.append(pd.Timestamp(start).tz_localize(None))
        return {"SPY": full[full.index >= calls[-1]]}
    monkeypatch.setattr(intraday, "_fetch_alpaca", fake)
    got = intraday.load_bars(["SPY"], "30m")["SPY"]
    assert calls[0] <= pd.Timestamp("2016-01-01") and len(got) == len(full)
    intraday.load_bars(["SPY"], "30m")
    assert calls[1] > pd.Timestamp("2024-12-01")                   # incremental afterwards


def test_core_overlay_no_lookahead_holds_core_overnight():
    from autotrader.intraday_rules import IntradayRule
    from autotrader.strategy import MarketData
    data = MarketData.from_bars(synthetic_intraday(["SPY"], "30m", start="2023-01-03", end="2024-12-31"))
    for p in ({"signal": "noise_area", "core": 0.7, "trend_days": 50},
              {"signal": "vwap_trend", "core": 0.6, "trend_days": 0, "long_only": False}):
        s = type("S", (IntradayRule,), {"rule": "core_overlay", "symbols": ["SPY"], "timeframe": "30m",
                                         "flat_overnight": False, "params": p})()
        cut = data.close.index[-300]
        trunc = MarketData(*(getattr(data, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
        full, part = intraday.intraday_target(s, data), intraday.intraday_target(s, trunc)
        assert np.allclose(full.loc[:cut].iloc[:-1].values, part.iloc[:-1].values), "looks ahead"
        assert (full.abs().sum(axis=1) <= 1 + 1e-9).all()
        last = full[intraday.last_bar_mask(full.index)]["SPY"]
        assert (last > 0).any()                         # the core is held overnight
        res = intraday.run(s, data)
        assert len(res.returns) > 100


def test_momentum_last_long_hold_cannot_look_ahead():
    from autotrader.intraday_rules import IntradayRule
    from autotrader.strategy import MarketData
    data = MarketData.from_bars(synthetic_intraday(["SPY"], "5m", start="2024-03-01", end="2024-05-31"))
    s = type("S", (IntradayRule,), {"rule": "momentum_last", "symbols": ["SPY"], "timeframe": "5m",
                                     "params": {"first_minutes": 360, "hold_minutes": 384, "min_move": 0.0}})()
    cut = data.close.index[-400]
    trunc = MarketData(*(getattr(data, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
    full, part = intraday.intraday_target(s, data), intraday.intraday_target(s, trunc)
    assert np.allclose(full.loc[:cut].iloc[:-1].values, part.iloc[:-1].values)


def test_engine_flags_a_rule_that_looks_ahead(monkeypatch):
    """2026-12-10: the pre-fix momentum_last (hold window opened before its signal existed) made Sharpe ~7 on
    random prices. The engine's own check must flag such a rule and the backtest must reject it."""
    import pandas as pd
    from autotrader import backtest, intraday_rules as ir
    from autotrader.intraday_rules import IntradayRule
    from autotrader.strategy import MarketData

    def old_momentum_last(data, p):
        c = data.close
        idx, day, tod, step, end = ir._ctx(data)
        fc = c[end == 570 + p["first_minutes"]]
        fc.index = fc.index.normalize()
        first_close = fc[~fc.index.duplicated()].reindex(day).set_axis(idx)
        sig = np.sign(first_close / intraday.prev_session_close(data) - 1)
        hold = (end >= 960 - p["hold_minutes"]) & (end < 960)
        return sig.where(pd.Series(hold, index=idx), 0.0, axis=0).fillna(0.0)

    data = MarketData.from_bars(synthetic_intraday(["SPY"], "5m", start="2024-01-02", end="2024-06-28"))
    params = {"first_minutes": 180, "hold_minutes": 480, "min_move": 0.0}
    s = type("S", (IntradayRule,), {"rule": "momentum_last", "symbols": ["SPY"], "timeframe": "5m",
                                     "params": params})()
    assert not intraday.looks_ahead(s, data)                      # the fixed rule is clean
    monkeypatch.setitem(ir.RULES, "momentum_last", old_momentum_last)
    assert intraday.looks_ahead(s, data)
    res = intraday.run(s, data)
    assert res.stats["looks_ahead"] and res.stats["sharpe"] > 3   # the bug's fake edge on random prices
    ok, reasons = backtest.evaluate(res)
    assert not ok and any("looks ahead" in r for r in reasons)


def test_retest_requeues_ideas_hit_by_a_fixed_bug(tmp_path, monkeypatch):
    import gzip
    import json
    from autotrader import backlog, retest
    bl = tmp_path / "backlog.jsonl"
    (tmp_path / "archive").mkdir()
    old = {"sharpe": 5.9, "tested_at": "2026-12-09T15:17:12Z"}
    rows = [
        {"name": "bad", "rule": "momentum_last", "status": "rejected", "params": {"first_minutes": 180, "hold_minutes": 480}, "result": old},
        {"name": "short_hold", "rule": "momentum_last", "status": "rejected", "params": {"first_minutes": 30, "hold_minutes": 30}, "result": old},
        {"name": "after_fix", "rule": "momentum_last", "status": "rejected", "params": {"first_minutes": 180, "hold_minutes": 480},
         "result": {"sharpe": 0.1, "tested_at": "2026-12-09T18:00:00Z"}},
    ]
    bl.write_text("".join(json.dumps(r) + "\n" for r in rows))
    arch = {"name": "arch_bad", "entry": {"name": "arch_bad", "rule": "momentum_last", "status": "rejected",
                                          "params": {"first_minutes": 45, "hold_minutes": 480}, "result": old}}
    with gzip.open(tmp_path / "archive" / "20261209T151800Z.jsonl.gz", "wt") as fh:
        fh.write(json.dumps(arch) + "\n")
    monkeypatch.setattr(backlog, "FILE", bl, raising=False)
    monkeypatch.setattr(backlog, "load", lambda: [json.loads(x) for x in bl.read_text().splitlines()])
    monkeypatch.setattr(backlog, "save", lambda es: bl.write_text("".join(json.dumps(e) + "\n" for e in es)))
    monkeypatch.setattr(retest, "STATE_DIR", tmp_path)
    monkeypatch.setattr(retest, "STRATEGY_DIR", tmp_path)
    pipe = {"strategies": {"bad": {"stage": "rejected"}, "short_hold": {}}}
    out = retest.run(pipe)
    assert out["momentum_last_lookahead"]["live"] == 1 and out["momentum_last_lookahead"]["archived"] == 1
    by = {e["name"]: e for e in backlog.load()}
    assert by["bad"]["status"] == "queued" and "result" not in by["bad"] and "bad" not in pipe["strategies"]
    assert by["arch_bad"]["status"] == "queued" and by["arch_bad"]["priority"] == 0
    assert by["short_hold"]["status"] == "rejected" and by["after_fix"]["status"] == "rejected"
    assert retest.run(pipe) == {}                                 # once per fix
