"""ML generator: leak-safe splits, walk-forward has no look-ahead, end-to-end run."""
import numpy as np
import pandas as pd

from autotrader.ml import cv, engine, generator
from autotrader.ml.strategy import MLStrategy
from autotrader.strategy import MarketData, load_file

from conftest import synthetic


def _truncate(m, cut):
    return MarketData(*(getattr(m, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))


def test_purge_and_embargo():
    T, h, emb = 300, 5, 10
    test = np.zeros(T, bool)
    test[100:150] = True
    train = cv.purged_train(T, test, h, emb)
    assert not train[100:150].any()
    for i in np.flatnonzero(train):          # no label window (i, i+h] reaches the test block
        assert not test[i + 1:i + h + 1].any()
    assert not train[150:160].any() and train[160]     # embargo after the block
    assert train[94] and not train[95]                  # purge before the block


def test_walk_forward_trains_only_on_known_outcomes(market):
    p = engine.full_params({"trade": ["SPY"], "context": ["SPY", "TLT"], "horizon": 10})
    ds = engine.build(market.subset(["SPY", "TLT"]), p)
    refits = engine.refit_positions(ds, p)
    assert refits and refits[0] >= ds.first_valid + p["min_train_days"]
    proba = engine.walk_forward(ds, p)
    assert np.isnan(proba[:refits[0]]).all() and np.isfinite(proba[refits[0]:]).any()


class _Demo(MLStrategy):
    symbols = ["IWM", "QQQ", "SPY", "TLT"]
    params = {"trade": ["SPY", "QQQ", "IWM"], "context": ["SPY", "TLT"], "mode": "rotation",
              "top_k": 2, "horizon": 5, "groups": ["momentum", "reversal", "cross_section", "market"],
              "vol_target": 0.15, "smooth": 3}


def test_ml_strategy_no_lookahead_and_leverage(market):
    s = _Demo()
    data = market.subset(s.symbols)
    cut = data.close.index[-300]
    full = s.target(data).loc[:cut]
    part = s.target(_truncate(data, cut))
    assert np.allclose(full.iloc[:-1].values, part.iloc[:-1].values)
    w = s.target(data)
    assert (w.abs().sum(axis=1) <= 1 + 1e-9).all() and w.abs().sum().sum() > 0


def test_network_finds_planted_edge():
    """Next-day returns mean-revert in this synthetic data; the net should find it OOS."""
    rng = np.random.default_rng(5)
    idx = pd.bdate_range("2010-01-01", "2022-12-31")
    e = rng.normal(0, 0.01, len(idx))
    r = np.zeros(len(idx))
    for t in range(1, len(idx)):
        r[t] = -0.35 * e[t - 1] + e[t] + 0.0002
    c = 100 * np.exp(np.cumsum(r))
    bars = {s: pd.DataFrame({"open": c, "high": c * 1.005, "low": c * 0.995, "close": c,
                             "volume": 1e6}, index=idx) for s in ("SPY", "TLT")}
    data = MarketData.from_bars(bars)
    p = {**engine.full_params({"trade": ["SPY"], "horizon": 1, "groups": ["reversal"]}),
         "epochs": 10}
    ds = engine.build(data, p)
    sc = cv.evaluate(ds, p, np.random.default_rng(0), cost_bps=0.0)
    assert sc["median_sharpe"] > 1.0 and sc["pct_positive"] >= 0.8


def test_generator_end_to_end(tmp_path, monkeypatch):
    monkeypatch.setattr("autotrader.state.STATE_DIR", tmp_path)
    syms = sorted({s for u in generator.UNIVERSES.values() for s in u} | set(generator.CONTEXT))
    data = MarketData.from_bars(synthetic(syms, seed=3))
    monkeypatch.setitem(generator.SCREEN, "min_median_sharpe", -99)   # force finalists for the test
    monkeypatch.setitem(generator.SCREEN, "min_pct_positive", 0)
    monkeypatch.setitem(generator.SCREEN, "must_beat_buy_hold", False)
    monkeypatch.setitem(generator.SCREEN, "min_trades_per_year", 0)
    monkeypatch.setitem(generator.HOLDOUT, "min_sharpe", -99)
    monkeypatch.setitem(generator.HOLDOUT, "max_drawdown", 1.0)
    out = generator.run(data=data, budget_minutes=2, max_designs=4, max_new=1, seed=1,
                        out_dir=tmp_path / "cand", log_file=tmp_path / "log.jsonl")
    assert out["designs"] == 4 and len(out["written"]) == 1
    assert out["holdout_period"][0] > out["research_period"][1]
    strat = load_file(tmp_path / "cand" / f"{out['written'][0]}.py")
    w = strat.target(data.subset(strat.symbols))
    assert (w.abs().sum(axis=1) <= 1 + 1e-9).all()
    st = __import__("json").loads((tmp_path / "ml" / "generator.json").read_text())
    assert st["holdout_looks"] == 1 and len(st["tried"]) == 4


def test_prediction_on_refit_day_ignores_the_future(market):
    """Cut the data exactly on a refit day: the model fitted there must be identical,
    which fails if any training row's outcome lies after that day."""
    s = _Demo()
    s.params = {**s.params, "smooth": 1, "vol_target": None}
    data = market.subset(s.symbols)
    p = engine.full_params(s.params)
    ds = engine.build(data, p)
    r = engine.refit_positions(ds, p)[-3]
    cut = data.close.index[r]
    a = engine.walk_forward(ds, p)[r]
    b = engine.walk_forward(engine.build(_truncate(data, cut), p), p)[r]
    assert np.allclose(a, b, equal_nan=True)


def test_entries_counts_round_trips():
    held = np.array([[0, 1], [1, 1], [1, 0], [0, 0], [1, 1]], float)
    assert cv._entries(held) == 4   # two entries in each column
