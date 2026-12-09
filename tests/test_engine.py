import numpy as np
import pandas as pd

from autotrader import backtest, blackday, combiner, ledger, montecarlo, risk
from autotrader.config import settings
from autotrader.indicators import month_end_mask
from autotrader.intraday import is_intraday
from autotrader.pipeline import test_strategy as run_battery
from autotrader.regime import classify
from autotrader.strategy import discover


def all_strategies():
    """Hand-written strategies in every stage, plus generated backlog ideas that are still live.
    Rejected backlog ideas are covered entry-by-entry in test_backlog.py."""
    from autotrader.families import BacklogStrategy
    # generated backlog ideas waiting in candidates/ (up to research_queue.batch_size of them) are covered
    # entry-by-entry in test_backlog.py too
    return [s for st, s in discover() if not (isinstance(s, BacklogStrategy) and st in ("rejected", "candidates"))
            and not is_intraday(s)]   # intraday strategies are covered in test_intraday.py


def live_strategies():
    """The full battery is slow, so run it only on strategies that can still trade."""
    from autotrader.families import BacklogStrategy
    return [s for st, s in discover() if st != "rejected" and not is_intraday(s)
            and not (isinstance(s, BacklogStrategy) and st == "candidates")]


def test_strategies_load():
    names = {s.name for s in all_strategies()}
    assert {"rsi2_mean_reversion", "ibs_mean_reversion", "turn_of_month"} <= names


def test_no_lookahead(wide_market):
    market = wide_market
    """Weights on truncated history must match weights on full history (no future data)."""
    cut = market.close.index[-300]
    trunc = type(market)(*(getattr(market, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
    for s in all_strategies():
        full = s.target(market.subset(s.symbols)).loc[:cut]
        part = s.target(trunc.subset(s.symbols))
        # month-end logic can differ only on the final truncated day
        a, b = full.iloc[:-1], part.iloc[:-1]
        assert np.allclose(a.values, b.values), f"{s.name} looks ahead"


def test_leverage_capped(wide_market):
    market = wide_market
    for s in all_strategies():
        w = s.target(market.subset(s.symbols))
        assert (w.abs().sum(axis=1) <= 1 + 1e-9).all(), s.name


def test_full_battery(wide_market, tmp_path, monkeypatch):
    monkeypatch.setattr("autotrader.state.RESULTS_DIR", tmp_path)
    monkeypatch.setattr("autotrader.state.STATE_DIR", tmp_path)
    reg = classify(wide_market.close["SPY"])
    for s in live_strategies():
        out = run_battery(s, wide_market, reg)
        assert set(out["tests"]) == {"backtest", "monte_carlo", "black_day", "market"}
        assert out["backtest"]["trades"] >= 1, s.name


def test_costs_reduce_returns(market):
    s = [x for x in all_strategies() if x.name == "ibs_mean_reversion"][0]
    a = backtest.run(s, market, cost_bps=0).stats["total_return"]
    b = backtest.run(s, market, cost_bps=10).stats["total_return"]
    assert b < a


def test_blackday_flags_crash():
    idx = pd.bdate_range("2020-01-01", "2020-12-31")
    r = pd.Series(0.0, index=idx)
    r.loc["2020-03-16"] = -0.12
    out = blackday.run(r)
    assert not out["passed"]


def test_montecarlo_good_vs_bad():
    rng = np.random.default_rng(0)
    good = pd.Series(rng.normal(0.001, 0.005, 2000))
    bad = pd.Series(rng.normal(-0.0005, 0.02, 2000))
    assert montecarlo.run(good)["passed"]
    assert not montecarlo.run(bad)["passed"]


def test_month_end_live_not_every_day():
    idx = pd.bdate_range("2026-11-02", "2026-11-12")   # incomplete month
    assert not month_end_mask(idx).iloc[-1]
    idx2 = pd.bdate_range("2026-10-01", "2026-10-30")
    assert month_end_mask(idx2).iloc[-1]


def test_combiner_caps_and_benches():
    approved = {"a": {"regime_perf": {"bull_calm": {"sharpe": 3.0}}},
                "b": {"regime_perf": {"bull_calm": {"sharpe": 0.5}}},
                "c": {"regime_perf": {"bull_calm": {"sharpe": 1.0}}}}
    out = combiner.allocate(approved, "bull_calm", {"c": {"drawdown": -0.2}})
    assert "c" in out["benched"]
    assert max(out["weights"].values()) <= settings()["combiner"]["max_strategy_weight"] + 1e-9


def test_risk_caps():
    out, notes = risk.apply_caps({"SPY": 50000, "QQQ": 50000, "IWM": 50000}, 100000)
    assert all(abs(v) <= 20000 + 1e-6 for v in out.values())
    ok, _ = risk.check_daily_loss(96000, 100000)
    assert not ok


def test_ledger_tracks_pnl():
    led = {"sleeves": {}}
    ledger.open_sleeve(led, "x", 10000, "forward_test")
    sl = led["sleeves"]["x"]
    ledger.rebalance(sl, {"SPY": 1.0}, {"SPY": 100.0}, "2026-01-02")
    eq = ledger.rebalance(sl, {"SPY": 1.0}, {"SPY": 110.0}, "2026-01-05")
    assert 10900 < eq < 11000
    assert ledger.stats(sl)["return"] > 0.09
