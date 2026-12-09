import numpy as np
import pandas as pd

from autotrader import backtest


def _series(daily, n=1500, start="2015-01-02"):
    idx = pd.bdate_range(start, periods=n)
    return pd.Series(daily, index=idx)


def test_beats_market_only_when_above_buy_and_hold():
    bench = (1 + _series(0.0005)).cumprod() * 100          # ~13% a year
    good = _series(0.0007)
    weak = _series(0.0002)                                   # positive but below the market
    assert backtest.market_check(good, bench)["beats"]
    mk = backtest.market_check(weak, bench)
    assert not mk["beats"] and mk["total_return"] > 0
    assert any("does not beat SPY" in r for r in backtest.market_reasons(mk))


def test_losing_strategy_always_fails_even_in_a_falling_market():
    bench = (1 + _series(-0.001)).cumprod() * 100
    loser = _series(-0.0002)                                 # loses less than the market, still a loss
    mk = backtest.market_check(loser, bench)
    assert not mk["beats"]
    assert any("lost money" in r for r in backtest.market_reasons(mk))


def test_benchmark_is_measured_over_the_strategy_dates_only():
    rng = np.random.default_rng(0)
    bench = (1 + _series(rng.normal(0.0004, 0.01, 3000), n=3000, start="2010-01-04")).cumprod() * 100
    strat = _series(0.0001, n=500, start="2018-01-02")
    mk = backtest.market_check(strat, bench)
    before = bench.loc[:strat.index[0]].iloc[-2]          # close the day before the strategy's first day
    expected = bench.loc[strat.index[-1]] / before - 1
    assert abs(mk["bench_total_return"] - expected) < 1e-9
    assert mk["start"] == "2018-01-02"
