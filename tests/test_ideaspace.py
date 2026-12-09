"""The idea space: millions of distinct ideas, common ones first, and never an idea that was tested before."""
from autotrader import ideaspace
from autotrader.evolve import signature


def _entries():
    es = [
        {"id": 1, "name": "a", "family": "ibs_reversion", "symbols": ["SPY"], "params": {}, "overlays": [],
         "summary": "IBS", "status": "rejected", "result": {"sharpe": 0.9, "excess_cagr": -0.01}},
        {"id": 2, "name": "b", "family": "ma_rule", "symbols": ["QQQ"], "params": {"kind": "ema", "mode": "trend"},
         "overlays": [], "summary": "MA", "status": "queued"},
        {"id": 3, "name": "c", "family": "ma_rule", "symbols": ["SPY"], "params": {"kind": "hma", "mode": "cross"},
         "overlays": [], "summary": "MA2", "status": "queued"},
        {"id": 4, "name": "d", "family": "intraday_orb", "rule": "orb", "symbols": ["SPY"], "timeframe": "15m",
         "flat_overnight": True, "params": {}, "overlays": [], "summary": "ORB", "status": "rejected",
         "result": {"sharpe": -0.2}},
    ]
    return es


def test_space_is_large_and_axes_valid():
    bs = ideaspace.bases(_entries(), archive=False)
    assert len(bs) == 4
    single = [b for b in bs if b.e["family"] == "ibs_reversion"][0]
    assert len(single.markets) > 20 and len(single.exits) > 5 and len(single.settings) > 5
    ma = [b for b in bs if b.e["family"] == "ma_rule"][0]
    assert ("kind", "hma") in ma.settings or ("kind", "ema") in ma.settings   # options seen in the backlog
    assert ideaspace.size(_entries(), archive=False) > 2000


def test_draw_never_repeats_or_recycles():
    es = _entries()
    tested = {signature(e) for e in es}
    first = ideaspace.draw(entries=es, seen=set(tested), want={"daily": 12, "minute": 4}, seed=1)
    assert len(first) >= 8          # at most 3 per rule per bucket here (the per-run cap)
    sigs = [signature(e) for e in first]
    assert len(sigs) == len(set(sigs)) and not set(sigs) & tested
    assert all(e["name"].startswith("ix") and e["origin"] == "ideaspace" for e in first)
    assert {e["idea_tier"] for e in first} <= {"common", "adjusted"}
    second = ideaspace.draw(entries=es + first, seen=tested | set(sigs), want={"daily": 12}, seed=2)
    assert not {signature(e) for e in second} & (tested | set(sigs))


def test_have_filter_and_common_tier_round_robin():
    es = _entries()
    out = ideaspace.draw(entries=es, seen=set(), want={"daily": 10}, seed=3, have={"SPY", "QQQ", "SHY", "IEF"})
    assert out and all(set(e["symbols"]) <= {"SPY", "QQQ", "SHY", "IEF"} for e in out)
    tier = ideaspace.common_tier(ideaspace.bases(es, archive=False), 3)
    assert len({b.e.get("rule") or b.e["family"] for b, _ in tier}) == 3
