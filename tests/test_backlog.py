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
        assert e["family"] in FAMILIES, e["name"]
        assert e.get("source") and e.get("summary"), e["name"]


@pytest.fixture(scope="module")
def cut_markets(wide_market):
    cut = wide_market.close.index[-300]
    trunc = type(wide_market)(*(getattr(wide_market, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
    return wide_market, trunc, cut


def test_every_backlog_idea_has_no_lookahead_and_no_leverage(cut_markets):
    market, trunc, cut = cut_markets
    bad = []
    for e in ENTRIES:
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
    for e in ENTRIES[:: max(1, len(ENTRIES) // 25)]:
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
