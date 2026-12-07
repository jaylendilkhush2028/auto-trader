import json

import numpy as np
import pandas as pd

from autotrader import backlog, evolve, network
from autotrader.universes import KIND

ENTRIES = backlog.load()


def _fake(n=40, seed=5):
    """Tested backlog ideas with known monthly returns: two unrelated groups of rules."""
    rng = np.random.default_rng(seed)
    singles = [e for e in ENTRIES if e["family"] != "blend" and e["family"] in KIND][:n]
    idx = pd.period_range("2010-01", periods=180, freq="M")
    common = [rng.normal(0, 0.03, len(idx)) for _ in range(2)]
    fake, rets = [], {}
    for i, e in enumerate(singles):
        e = {k: v for k, v in e.items() if k not in ("result", "evolved", "parent", "generation")}
        e["status"] = "rejected"
        e["result"] = {"sharpe": 0.8, "tests": {"backtest": False, "monte_carlo": True, "black_day": True}}
        fake.append(e)
        rets[e["name"]] = 0.006 + common[i % 2] + rng.normal(0, 0.01, len(idx))
    return fake, pd.DataFrame(rets, index=idx)


def test_candidates_pick_unrelated_pairs_from_different_rules():
    fake, R = _fake()
    cfg = network._cfg()
    c = network.candidates(fake, R, cfg)
    assert c, "two unrelated groups should give pairings"
    by = {e["name"]: e for e in fake}
    for x in c:
        assert x["corr"] <= cfg["max_corr"]
        assert by[x["a"]]["family"] != by[x["b"]]["family"]
        assert x["gain"] >= 0  # the blend beats both parts on paper
    assert [x["est_sharpe"] for x in c] == sorted((x["est_sharpe"] for x in c), reverse=True)


def test_propose_queues_runnable_blends_once(tmp_path, monkeypatch):
    fake, R = _fake()
    bl = tmp_path / "backlog.jsonl"
    bl.write_text("".join(json.dumps(e) + "\n" for e in fake))
    monkeypatch.setattr(backlog, "FILE", bl)
    entries = backlog.load()
    cfg = {**network._cfg(), "proposals_per_run": 4, "max_per_strategy": 1}
    q = network.propose(entries, R, cfg)
    assert 0 < len(q) <= 4
    kids = [e for e in entries if e.get("origin") == "network"]
    assert len(kids) == len(q)
    used = [x for k in kids for x in (k["parent"], k["partner"])]
    assert len(used) == len(set(used)), "max_per_strategy=1 means each strategy is used once"
    for k in kids:
        assert k["family"] == "blend" and k["status"] == "queued" and k["params"]["risk_parity"]
        assert not k["name"].startswith("ml_")
        s = backlog.make_strategy(k)
        assert s.symbols
    # the same pairings are never queued twice
    again = network.propose(entries, R, cfg)
    sigs = [evolve.signature(e) for e in entries]
    assert len(sigs) == len(set(sigs))
    assert not {x["name"] for x in again} & {x["name"] for x in q}


def test_build_returns_nodes_and_edges_for_current_repo():
    out = network.build()
    ids = {n["id"] for n in out["nodes"]}
    assert all(e["s"] in ids and e["t"] in ids for e in out["edges"])
    assert {e["type"] for e in out["edges"]} <= {"lineage", "blend", "similar", "proposed"}
    assert out["queued_now"] == []  # build() without queue=True never touches the backlog
