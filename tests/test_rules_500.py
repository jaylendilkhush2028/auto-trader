"""Rules for categories 51-500 (indicator_rules, pattern_rules, flow_rules, stat_rules): no look-ahead, weight cap,
they trade, and the 51-500 backlog seed only produces ideas whose rule exists."""
import numpy as np
import pytest

from autotrader.families import FAMILIES, OVERLAYS, compute
from autotrader.pattern_rules import PATTERNS
from autotrader.stat_rules import ML_MODELS
from autotrader.strategy import MarketData
from tests.test_price_action import realistic

S = ["SPY"]
CASES = (
    [("ma_rule", S, {"kind": k, "mode": "cross", "fast": 10, "slow": 40}) for k in
     ("sma", "ema", "wma", "hma", "dema", "tema", "zlema", "kama")]
    + [("ma_rule", S, {"kind": "ema", "mode": m}) for m in
       ("trend", "triple", "ribbon", "envelope", "pullback", "bounce", "reversal", "slope", "mtf")]
    + [("osc_rule", S, {"ind": i, "mode": m}) for i in ("rsi", "cci", "stoch", "mfi", "tsi", "macd_hist", "obv", "di")
       for m in ("zero", "signal", "divergence")]
    + [("osc_rule", S, {"ind": "rsi", "mode": "level", "trend": 200}), ("osc_rule", S, {"ind": "cci", "mode": "hidden_divergence"})]
    + [(f, S, {}) for f in ("rsi_failure_swing", "rsi_range_shift", "elder_ray", "parabolic_sar", "keltner_reversion")]
    + [("bollinger_rule", S, {"mode": m}) for m in ("walk", "width", "reentry")]
    + [("atr_rule", S, {"mode": m}) for m in ("breakout", "stop")]
    + [("chart_pattern", ["SPY", "QQQ", "XLK"], {"pattern": p}) for p in PATTERNS]
    + [("flag_pattern", S, {}), ("rounding", S, {})]
    + [("fib_rule", S, {"mode": m}) for m in ("retrace", "extension", "ote", "elliott")]
    + [("harmonic", ["SPY", "QQQ", "XLK"], {"pattern": p}) for p in ("gartley", "bat", "abcd")]
    + [("bar_breakout", S, {"kind": k}) for k in ("prev_day", "prev_week", "prev_month", "inside_day", "outside_day",
                                                  "nr4", "three_bar", "turtle_soup", "failed_breakout", "vcp", "compression")]
    + [("vsa_signal", S, {"signal": s}) for s in ("stopping_volume", "no_supply", "absorption", "effort_vs_result", "volume_divergence")]
    + [("wyckoff", S, {"event": e}) for e in ("spring", "sos", "lps", "upthrust")]
    + [("ict_zone", S, {"model": m, "entry": e}) for m in ("ifvg", "bpr", "rejection", "propulsion") for e in ("edge", "mid")]
    + [("liquidity_pool", S, {"mode": m}) for m in ("sweep", "run")]
    + [("ict_2022", S, {}), ("weekly_profile", S, {}), ("smt_divergence", ["SPY", "QQQ"], {"a": "SPY", "b": "QQQ"})]
    + [("volume_profile", S, {"mode": m}) for m in ("val_bounce", "poc_reclaim")]
    + [(f, S, {}) for f in ("ou_reversion", "kalman_trend", "markov_chain", "bayes_updown", "hmm_regime", "q_learning")]
    + [("kalman_pairs", ["XLK", "QQQ"], {"a": "XLK", "b": "QQQ"})]
    + [("wf_model", S, {"model": m}) for m in ("logistic", "random_forest", "ensemble")]
)


@pytest.fixture(scope="module")
def market():
    m = realistic(["SPY", "QQQ", "XLK"], n=2000)
    cut = m.close.index[-300]
    return m, cut, MarketData(*(getattr(m, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))


@pytest.mark.parametrize("fam,syms,params", CASES, ids=[f"{c[0]}-{c[2]}" for c in CASES])
def test_rule_no_lookahead_and_capped(market, fam, syms, params):
    m, cut, trunc = market
    assert fam in FAMILIES
    if fam == "wf_model":
        pytest.importorskip("sklearn")   # in requirements.txt; a local checkout may not have installed it yet
    full, part = compute(m, fam, syms, params, []), compute(trunc, fam, syms, params, [])
    assert np.allclose(full.loc[:cut].iloc[:-1].values, part.iloc[:-1].values), "looks ahead"
    assert (full.abs().sum(axis=1) <= 1 + 1e-9).all()


@pytest.mark.parametrize("ov", ["chandelier", "time_exit", "breakeven", "scale_in", "scale_out", "kelly", "atr_size", "atr_filter"])
def test_exit_overlays_no_lookahead(market, ov):
    m, cut, trunc = market
    assert ov in OVERLAYS
    p = {"kind": "ema", "mode": "trend", "n": 50}
    full, part = compute(m, "ma_rule", S, p, [ov]), compute(trunc, "ma_rule", S, p, [ov])
    assert np.allclose(full.loc[:cut].iloc[:-1].values, part.iloc[:-1].values)
    assert (full.abs().sum(axis=1) <= 1 + 1e-9).all()


def test_ml_models_listed():
    assert {"logistic", "random_forest", "gbm", "mlp", "svm", "ensemble"} <= set(ML_MODELS)


def test_seed_500_entries_use_known_rules():
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))
    import backlog_seed_500 as b
    from autotrader.intraday_rules import RULES
    names = [e["name"] for e in b.entries]
    assert len(b.entries) > 1000 and len(names) == len(set(names))
    for e in b.entries:
        assert not e["name"].startswith(("ml_", "user_"))
        assert (e.get("rule") in RULES) if e.get("timeframe") else (e["family"] in FAMILIES)


def test_l1_logistic_models_build_on_this_scikit_learn():
    """'lasso' / 'elastic_net' walk-forward models: scikit-learn 1.8+ removed LogisticRegression(penalty=...)."""
    import numpy as np
    from sklearn.linear_model import LogisticRegression
    from autotrader.stat_rules import _logit_l1
    X = np.random.default_rng(0).normal(size=(200, 3))
    y = (X[:, 0] > 0).astype(int)
    for r, kw in ((1.0, {"solver": "liblinear"}), (0.5, {"solver": "saga", "max_iter": 2000})):
        assert _logit_l1(LogisticRegression, r, C=0.1, **kw).fit(X, y).score(X, y) > 0.8
