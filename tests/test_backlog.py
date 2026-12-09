import json

import numpy as np
import pytest

from autotrader import backlog, multiple_testing
from autotrader.families import FAMILIES
from autotrader.strategy import load_file

ENTRIES = backlog.load()


def test_backlog_is_well_formed():
    names = [e["name"] for e in ENTRIES]
    assert len(names) == len(set(names)), "duplicate backlog names"
    assert all(not n.startswith("ml_") for n in names), "ml_ prefix belongs to the ML generator"
    for e in ENTRIES:
        assert e["family"] in FAMILIES or e["family"] == "blend" or (
            e.get("timeframe") and e["family"] == "intraday_" + e.get("rule", "")), e["name"]
        assert e.get("source") and e.get("summary"), e["name"]


@pytest.fixture(scope="module")
def cut_markets(wide_market):
    cut = wide_market.close.index[-300]
    trunc = type(wide_market)(*(getattr(wide_market, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
    return wide_market, trunc, cut


def _to_check():
    """Every idea still waiting to be tested, plus a fixed sample of tested ones (keeps CI fast
    as the backlog grows into the thousands)."""
    testing = [e for e in ENTRIES if e.get("status") == "testing"]
    queued = [e for e in ENTRIES if e.get("status") == "queued"]
    done = [e for e in ENTRIES if e.get("status") not in ("queued", "testing")]
    # the 2026-12-09 grid (g_*, thousands of ideas) was checked in full when it was added, so CI samples it;
    # every other queued idea (evolution / network children, hand-added ideas) is checked in full
    # 2-hour sprints (sp<id>_*) queue thousands of variations of known rules; each was run-checked when queued and
    # every sprint-invented rule is look-ahead tested in test_sprint.py, so CI samples them like the grid
    def bulk(e):
        return e["name"].startswith("g_") or e.get("origin") == "sprint"
    grid = [e for e in queued if bulk(e)]
    other = [e for e in queued if not bulk(e)]
    out = testing + other + grid[:: max(1, len(grid) // 300)] + done[:: max(1, len(done) // 100)]
    return [e for e in out if not e.get("timeframe")]   # intraday ideas are checked in test_intraday.py


def test_every_backlog_idea_has_no_lookahead_and_no_leverage(cut_markets):
    market, trunc, cut = cut_markets
    bad = []
    for e in _to_check():
        s = backlog.make_strategy(e)
        full = s.target(market.subset(s.symbols))
        part = s.target(trunc.subset(s.symbols))
        if not np.allclose(full.loc[:cut].iloc[:-1].values, part.iloc[:-1].values):
            bad.append((e["name"], "looks ahead"))
        if (full.abs().sum(axis=1) > 1 + 1e-9).any():
            bad.append((e["name"], "leverage"))
        if e.get("trade_symbols"):
            assert set(full.columns) <= set(e["trade_symbols"]), e["name"]
    assert not bad, bad


def test_generated_candidate_file_matches_backlog(cut_markets, tmp_path):
    market, _, _ = cut_markets
    for e in [x for x in ENTRIES if not x.get("timeframe")][:: max(1, len(ENTRIES) // 25)]:
        p = tmp_path / f"{e['name']}.py"
        p.write_text(backlog.candidate_source(e))
        s = load_file(p)
        ref = backlog.make_strategy(e)
        a, b = s.target(market.subset(s.symbols)), ref.target(market.subset(ref.symbols))
        assert np.allclose(a.values, b.values), e["name"]


def test_fill_tops_up_candidates(tmp_path, monkeypatch):
    for st in ("candidates", "forward_test", "approved", "rejected"):
        (tmp_path / "strategies" / st).mkdir(parents=True)
    bl, log = tmp_path / "backlog.jsonl", tmp_path / "log.jsonl"
    # fresh copies: the live backlog's statuses change as the pipeline tests ideas
    fresh = [{**e, "status": "queued"} for e in ENTRIES[:10]]
    for e in fresh:
        e.pop("result", None)
    bl.write_text("".join(json.dumps(e) + "\n" for e in fresh))
    monkeypatch.setattr(backlog, "FILE", bl)
    monkeypatch.setattr(backlog, "LOG", log)
    monkeypatch.setattr(backlog, "STRATEGY_DIR", tmp_path / "strategies")
    assert len(backlog.fill(4)) == 4
    assert backlog.fill(4) == []          # already 4 waiting
    (tmp_path / "strategies" / "candidates" / f"{ENTRIES[0]['name']}.py").unlink()
    assert len(backlog.fill(4)) == 1
    assert len(log.read_text().splitlines()) == 5
    statuses = [e["status"] for e in backlog.load()]
    assert statuses.count("testing") == 5


def test_deflated_sharpe_penalises_many_trials():
    rng = np.random.default_rng(0)
    trials = list(rng.normal(0.4, 0.3, 500))
    few = multiple_testing.deflated_sharpe(1.2, 4000, 0.0, 3.0, 2, trials[:2])
    many = multiple_testing.deflated_sharpe(1.2, 4000, 0.0, 3.0, 500, trials)
    assert many < few
    assert multiple_testing.deflated_sharpe(2.5, 4000, 0.0, 3.0, 500, trials) > 0.95


def test_evolve_breeds_valid_children(tmp_path, monkeypatch):
    from autotrader import evolve
    rng = np.random.default_rng(3)
    fake = []
    for i, e in enumerate(ENTRIES[:60]):
        e = {k: v for k, v in e.items() if k not in ("result", "evolved")}
        e["status"] = "rejected"
        e["result"] = {"sharpe": float(rng.uniform(0.3, 0.95)), "trades": int(rng.integers(20, 400)),
                       "tests": {"backtest": False, "monte_carlo": bool(i % 2), "black_day": bool(i % 3)}}
        fake.append(e)
    bl = tmp_path / "backlog.jsonl"
    bl.write_text("".join(json.dumps(e) + "\n" for e in fake))
    monkeypatch.setattr(backlog, "FILE", bl)
    new = evolve.run()
    assert new, "near-misses should produce children"
    out = backlog.load()
    kids = [e for e in out if e["name"] in set(new)]
    assert len({evolve.signature(k) for k in kids}) == len(kids)
    assert all(k["status"] == "queued" and k["parent"] for k in kids)
    assert any(k["family"] == "blend" for k in kids)
    assert sum(1 for e in out if e.get("evolved")) <= evolve._cfg()["parents_per_run"]
    # second run breeds from different parents (each parent is used once)
    again = evolve.run()
    assert not set(again) & set(new)
    # children run and don't look ahead
    from autotrader.strategy import MarketData
    from conftest import synthetic
    syms = sorted({s for k in kids for s in k["symbols"]})
    m = MarketData.from_bars(synthetic(syms, start="2012-01-01"))
    cut = m.close.index[-200]
    tr = MarketData(*(getattr(m, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
    for k in kids[:: max(1, len(kids) // 15)]:
        s = backlog.make_strategy(k)
        a = s.target(m.subset(s.symbols)).loc[:cut].iloc[:-1]
        b = s.target(tr.subset(s.symbols)).iloc[:-1]
        assert np.allclose(a.values, b.values), k["name"]
        assert (s.target(m.subset(s.symbols)).abs().sum(axis=1) <= 1 + 1e-9).all()


def test_continue_rule(monkeypatch):
    from autotrader import config
    real = config.settings()
    cfg = {**real, "research_queue": {**real["research_queue"], "count_luck_flagged": False, "target_passes": 10}}
    monkeypatch.setattr(backlog, "settings", lambda: cfg)
    pipe = {"strategies": {f"s{i}": {"stage": "forward_test", "luck_flag": i < 3} for i in range(10)}, "runs": []}
    go, why = backlog.should_continue(pipe)
    assert go, why                        # 10 passes but 3 look like luck -> keep going
    for i in range(3):
        pipe["strategies"][f"x{i}"] = {"status": "passed tests, waiting for a forward-test slot"}
    go, why = backlog.should_continue(pipe)
    assert not go and "target" in why


def test_idea_key_groups_variants():
    def strat(e):
        return backlog.make_strategy(e)
    a = {"name": "a", "family": "blend", "symbols": ["SPY"], "params": {"parts": [
        {"family": "stock_bond_corr_regime", "symbols": ["QQQ", "TLT"]}, {"family": "ibs_reversion", "symbols": ["XLK"]}],
        "risk_parity": True}}
    b = {**a, "name": "b", "params": {"parts": list(reversed(a["params"]["parts"])), "risk_parity": False}}
    c = {"name": "c", "family": "ibs_reversion", "symbols": ["SPY"], "params": {}}
    assert backlog.idea_key(strat(a)) == backlog.idea_key(strat(b)) != backlog.idea_key(strat(c))


def test_continue_rule_counts_flagged_when_configured(monkeypatch):
    from autotrader import config
    real = config.settings()
    cfg = {**real, "research_queue": {**real["research_queue"], "count_luck_flagged": True, "target_passes": 10}}
    monkeypatch.setattr(backlog, "settings", lambda: cfg)
    pipe = {"strategies": {f"s{i}": {"stage": "forward_test", "luck_flag": True} for i in range(10)}, "runs": []}
    go, why = backlog.should_continue(pipe)
    assert not go and "target" in why


def test_continue_never_stops_on_passes_when_target_is_zero(monkeypatch):
    from autotrader import config
    real = config.settings()
    cfg = {**real, "research_queue": {**real["research_queue"], "target_passes": 0}}
    monkeypatch.setattr(backlog, "settings", lambda: cfg)
    pipe = {"strategies": {f"s{i}": {"stage": "forward_test"} for i in range(50)}, "runs": []}
    go, why = backlog.should_continue(pipe)
    assert go or "target" not in why


def test_autogen_refills_with_valid_unique_ideas(tmp_path, monkeypatch):
    from autotrader import autogen, evolve
    bl = tmp_path / "backlog.jsonl"
    fake = []
    for i, e in enumerate(ENTRIES[:: max(1, len(ENTRIES) // 80)]):
        e = dict(e, status="rejected", result={"sharpe": 0.8, "excess_cagr": -0.02 * (i % 5)})
        fake.append(e)
    bl.write_text("".join(json.dumps(e) + "\n" for e in fake))
    monkeypatch.setattr(backlog, "FILE", bl)
    monkeypatch.setattr(autogen, "_cfg", lambda: {"refill_below": 50, "refill_to": 60, "max_lev": 3})
    new = autogen.refill(seed=1)
    assert 40 <= len(new) <= 60
    out = backlog.load()
    kids = [e for e in out if e["name"] in set(new)]
    assert len({evolve.signature(k) for k in kids}) == len(kids)
    assert all(k["status"] == "queued" and k["source"] and k["summary"] for k in kids)
    assert autogen.refill(seed=2) == []        # full again: nothing added


def test_archive_moves_rejects_out_and_keeps_trial_count(tmp_path, monkeypatch):
    from autotrader import archive, multiple_testing, state
    bl = tmp_path / "backlog.jsonl"
    entries, recs = [], {}
    for i, e in enumerate([x for x in ENTRIES if not x.get("timeframe")][:60]):
        sh = 0.1 + i / 100
        e = dict(e, id=i + 1, status="rejected", result={"sharpe": round(sh, 2), "excess_cagr": -0.05})
        entries.append(e)
        recs[e["name"]] = {"stage": "rejected", "status": "failed pre-forward tests",
                           "backtest": {"sharpe": sh, "days": 3000, "skew": 0.0, "kurtosis": 3.0}}
    bl.write_text("".join(json.dumps(e) + "\n" for e in entries))
    monkeypatch.setattr(backlog, "FILE", bl)
    monkeypatch.setattr(archive, "INDEX", tmp_path / "backlog_archive.tsv")
    monkeypatch.setattr(archive, "ARCHIVE_DIR", tmp_path / "archive")
    monkeypatch.setattr(archive, "ROOT", tmp_path)
    monkeypatch.setattr(state, "STATE_DIR", tmp_path)
    # archive.py imported these by value: patch its own copies or the test deletes real repo files
    monkeypatch.setattr(archive, "STATE_DIR", tmp_path)
    monkeypatch.setattr(archive, "STRATEGY_DIR", tmp_path / "strategies")
    monkeypatch.setattr(archive, "_cfg", lambda pipe=None: {"keep_notable": 5, "keep_per_bucket": 10})
    pipe = {"strategies": recs}
    before = multiple_testing.annotate(pipe)
    out = archive.run(pipe)
    kept = backlog.load()
    assert out["archived"] == 60 - len(kept) and len(kept) <= 15
    assert len(pipe["strategies"]) == len(kept)
    after = multiple_testing.annotate(pipe)
    assert after["trials"] == before["trials"] == 60
    assert abs(after["sharpe_needed_to_beat_luck"] - before["sharpe_needed_to_beat_luck"]) < 1e-6
    gone = next(e["name"] for e in entries if e["name"] not in {k["name"] for k in kept})
    assert archive.read(gone)["record"]["stage"] == "rejected"
    sigs, names, top = backlog.taken()
    assert gone in names and top == 60


def test_continue_uses_monthly_free_minutes(monkeypatch):
    from autotrader import config
    real = config.settings()
    cfg = {**real, "research_queue": {**real["research_queue"], "target_passes": 0, "monthly_free_minutes": 2000,
                                      "reserve_minutes_per_day": 25, "daily_minutes": 60}}
    monkeypatch.setattr(backlog, "settings", lambda: cfg)
    monkeypatch.setattr(backlog, "_days_left_in_month", lambda: 10)      # reserve 250
    monkeypatch.delenv("REPO_PRIVATE", raising=False)
    today = __import__("datetime").date.today().isoformat()
    pipe = {"strategies": {}, "runs": [{"at": f"{today}T01:00:00Z", "minutes": 30}] * 20}   # way past the daily cap
    monkeypatch.setattr(backlog, "month_minutes_used", lambda: 1000.0)
    go, why = backlog.should_continue(pipe)
    if "backlog empty" in why:
        return
    assert go, why                      # 2000 - 250 - 1000 = 750 free: the daily caps no longer pause it
    monkeypatch.setattr(backlog, "month_minutes_used", lambda: 1730.0)
    go, why = backlog.should_continue(pipe)
    assert not go and "nearly used" in why
    monkeypatch.setattr(backlog, "month_minutes_used", lambda: None)   # lookup failed -> old daily caps
    go, why = backlog.should_continue(pipe)
    assert not go and "daily" in why


def test_test_many_stops_at_deadline(monkeypatch):
    import time
    from autotrader import pipeline
    calls = []
    monkeypatch.setattr(pipeline, "_test_one", lambda i: (calls.append(i), time.sleep(0.01), {"passed": False})[2])
    monkeypatch.setattr(pipeline.intraday, "preload", lambda s: 0)
    monkeypatch.setenv("AUTOTRADER_WORKERS", "1")
    strats = [type("S", (), {"name": f"s{i}"})() for i in range(50)]
    out = pipeline._test_many(strats, None, None, deadline=time.time() + 0.1)
    assert 0 < len(out) < 50 and set(out) <= {s.name for s in strats}
    out = pipeline._test_many(strats, None, None)
    assert len(out) == 50


def test_autogen_drops_intraday_variation_that_looks_ahead(monkeypatch):
    from autotrader import autogen, intraday_rules
    monkeypatch.setitem(intraday_rules.RULES, "peek", lambda data, p: (data.close.shift(-3) > data.close).astype(float) * 0.5)
    e = {"rule": "peek", "family": "intraday_peek", "symbols": ["SPY"], "timeframe": "30m", "flat_overnight": False,
         "params": {}, "name": "x"}
    assert not autogen._intraday_ok(e)
    assert autogen._intraday_ok({**e, "rule": "vwap_trend", "flat_overnight": True})
