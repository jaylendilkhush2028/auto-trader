import json
import random

import numpy as np
import pandas as pd
import pytest

from autotrader import backlog, laptop, sprint, sprint_families
from autotrader.evolve import signature


def test_implied_avg_corr_is_the_vol_weighted_average_pairwise_correlation():
    rng = np.random.default_rng(3)
    common = rng.normal(0, 0.01, 400)
    r = pd.DataFrame({f"a{i}": 0.5 * common + rng.normal(0, 0.005 * (i + 1), 400) for i in range(5)})
    got = sprint_families.implied_avg_corr(r, 60).iloc[-1]
    w = r.iloc[-60:]
    c, sd = w.corr().values, w.std().values
    off = ~np.eye(5, dtype=bool)
    want = (c * np.outer(sd, sd))[off].sum() / np.outer(sd, sd)[off].sum()
    assert got == pytest.approx(want, abs=1e-9)


@pytest.mark.parametrize("fam", sorted({f for c in sprint_families.NEW_CATEGORIES.values() for f in c["families"]}))
def test_sprint_rules_have_no_lookahead_and_no_leverage(wide_market, fam):
    rng = random.Random(0)
    cut = wide_market.close.index[-300]
    trunc = type(wide_market)(*(getattr(wide_market, f).loc[:cut] for f in ("open", "high", "low", "close", "volume")))
    have = set(wide_market.close.columns)
    checked = 0
    for _ in range(60):
        e = sprint_families.SAMPLERS[fam](rng)
        if not set(e["symbols"]) <= have:
            continue
        s = backlog.make_strategy({**e, "name": "t", "summary": "t"})
        full, part = s.target(wide_market.subset(s.symbols)), s.target(trunc.subset(s.symbols))
        assert np.allclose(full.loc[:cut].iloc[:-1].values, part.iloc[:-1].values), e
        assert (full.abs().sum(axis=1) <= 1 + 1e-9).all(), e
        assert set(full.columns) <= set(e["trade_symbols"])
        checked += 1
    assert checked >= 10, f"{fam}: the test market lacks the ETFs its sampler uses"


def test_every_category_family_exists():
    from autotrader.families import FAMILIES
    from autotrader.intraday_rules import RULES
    for name, c in sprint.categories().items():
        assert all(f in FAMILIES for f in c["families"]), name
        assert all(r in RULES for r in c["rules"]), name
    for k, v in sprint_families.NEW_CATEGORIES.items():
        assert v["source"] and v["why"] and v["summary"] and v["families"], k


def test_split_shared_holds_then_gives_the_new_category_its_share():
    now = "2026-12-09T05:30:00Z"
    new = [{"name": f"n{i}", "share": 0.1, "hold_until": "2026-12-09T05:20:00Z", "share_until": "2026-12-09T06:20:00Z"}
           for i in range(100)]
    held = [{**e, "name": "h" + e["name"], "hold_until": "2026-12-09T06:00:00Z"} for e in new[:5]]
    rest = [{"name": f"o{i}"} for i in range(500)]
    shared, others = sprint.split_shared(new + held + rest, 400, now)
    assert len(shared) == 40 and all(e["name"].startswith("n") for e in shared)
    assert not any(e["name"].startswith("h") for e in shared + others)
    # after its hour the new category is ordinary queue again
    shared, others = sprint.split_shared(new + rest, 400, "2026-12-09T07:00:00Z")
    assert shared == [] and len(others) == 600


def test_laptop_batch_is_ten_percent_new_category(monkeypatch):
    daily = [e for e in backlog.load() if not e.get("timeframe") and e["family"] != "blend"][:500]
    now = sprint.now_utc()
    lo, hi = (now - pd.Timedelta(minutes=5)).strftime(sprint.FMT), (now + pd.Timedelta(minutes=55)).strftime(sprint.FMT)
    entries = [{**e, "status": "queued", "share": 0.1, "hold_until": lo, "share_until": hi} if i < 100
               else {**{k: v for k, v in e.items() if k not in ("share", "hold_until", "share_until")},
                     "status": "queued"} for i, e in enumerate(daily)]  # old sprints' expired share fields
    have = {s for e in entries for s in e["symbols"]}
    got = laptop.next_ideas(entries, set(), have, 200, seed=1)
    assert len(got) == 200
    assert sum(1 for e in got if e.get("share")) == 20


def test_fill_skips_held_ideas_and_caps_the_share(tmp_path, monkeypatch):
    for st in ("candidates", "forward_test", "approved", "rejected"):
        (tmp_path / "strategies" / st).mkdir(parents=True)
    daily = [e for e in backlog.load() if not e.get("timeframe") and e["family"] != "blend"][:60]
    now = sprint.now_utc()
    later = (now + pd.Timedelta(minutes=30)).strftime(sprint.FMT)
    lo, hi = (now - pd.Timedelta(minutes=5)).strftime(sprint.FMT), (now + pd.Timedelta(minutes=55)).strftime(sprint.FMT)
    fresh = []
    for i, e in enumerate(daily):
        e = {**e, "status": "queued", "priority": 0}
        e.pop("result", None)
        if i < 20:
            e.update(share=0.1, hold_until=lo, share_until=hi)
        elif i < 30:
            e.update(share=0.1, hold_until=later, share_until=hi)
        fresh.append(e)
    bl = tmp_path / "backlog.jsonl"
    bl.write_text("".join(json.dumps(e) + "\n" for e in fresh))
    monkeypatch.setattr(backlog, "FILE", bl)
    monkeypatch.setattr(backlog, "LOG", tmp_path / "log.jsonl")
    monkeypatch.setattr(backlog, "STRATEGY_DIR", tmp_path / "strategies")
    added = set(backlog.fill(20))
    assert len(added) == 20
    names = [e["name"] for e in fresh]
    assert len(added & set(names[:20])) == 2           # 10% of the batch
    assert not added & set(names[20:30])               # held for later


def test_fill_gives_the_share_even_when_the_new_category_sits_at_the_back(tmp_path, monkeypatch):
    # sprint 7: its ideas had priority 5 behind 10k priority-1 ideas and got 0 pipeline tests in their hour
    for st in ("candidates", "forward_test", "approved", "rejected"):
        (tmp_path / "strategies" / st).mkdir(parents=True)
    daily = [e for e in backlog.load() if not e.get("timeframe") and e["family"] != "blend"][:60]
    now = sprint.now_utc()
    lo, hi = (now - pd.Timedelta(minutes=5)).strftime(sprint.FMT), (now + pd.Timedelta(minutes=55)).strftime(sprint.FMT)
    fresh = []
    for i, e in enumerate(daily):
        e = {k: v for k, v in e.items() if k not in ("result", "share", "hold_until", "share_until")}
        e.update(status="queued", priority=5 if i < 20 else 1)
        if i < 20:
            e.update(share=0.1, hold_until=lo, share_until=hi)
        fresh.append(e)
    bl = tmp_path / "backlog.jsonl"
    bl.write_text("".join(json.dumps(e) + "\n" for e in fresh))
    monkeypatch.setattr(backlog, "FILE", bl)
    monkeypatch.setattr(backlog, "LOG", tmp_path / "log.jsonl")
    monkeypatch.setattr(backlog, "STRATEGY_DIR", tmp_path / "strategies")
    added = set(backlog.fill(20))
    assert len(added) == 20
    assert len(added & {e["name"] for e in fresh[:20]}) == 2


def test_plan_queues_new_unique_ideas_and_reports(tmp_path, monkeypatch):
    monkeypatch.setattr(sprint, "LOG", tmp_path / "sprints.jsonl")
    monkeypatch.setattr(sprint, "DIR", tmp_path)
    monkeypatch.setattr(sprint, "REPORTS", tmp_path / "reports")
    # the empty log makes the test sprint reuse a real, already archived sprint's id: leave those ideas out
    monkeypatch.setattr(sprint, "_archived", lambda prefix: [])
    entries = backlog.load()
    bl = tmp_path / "backlog.jsonl"
    bl.write_text("".join(json.dumps(e) + "\n" for e in entries))
    monkeypatch.setattr(backlog, "FILE", bl)
    cat = next(iter(sprint_families.NEW_CATEGORIES))
    rec = sprint.plan(cat, seed=5, per_category=15, new_n=12)
    ideas = rec["ideas"]
    assert len(rec["categories"]) == 3 and cat not in rec["categories"]
    old = {signature(e) for e in entries}
    sigs = [signature(e) for e in ideas]
    assert len(set(sigs)) == len(sigs) and not set(sigs) & old
    assert all(e["name"].startswith(f"sp{rec['id']}_") for e in ideas)
    assert sum(e["sprint_category"] == cat for e in ideas) == 12
    assert all(e.get("hold_until") for e in ideas if e["sprint_category"] == cat)
    assert len(backlog.load()) == len(entries) + len(ideas)
    # pretend the laptop tested the new category in its hour, and one idea passed
    nc = [e for e in ideas if e["sprint_category"] == cat]
    t = rec["new_category"]["hold_until"]
    lap = [{"name": e["name"], "sig": signature(e), "passed": i == 0,
            "result": {"sharpe": 1.2 if i == 0 else 0.4, "max_drawdown": -0.1, "cagr": 0.2, "excess_cagr": 0.03,
                       "tested_at": t}} for i, e in enumerate(nc)]
    lap += [{"name": f"lap_x{i}_sma_trend", "sig": f"x{i}", "passed": False,
             "result": {"sharpe": 0.1, "max_drawdown": -0.3, "cagr": 0.0, "excess_cagr": -0.1, "tested_at": t}}
            for i in range(108)]
    monkeypatch.setattr(sprint, "laptop_records", lambda since=None: lap)
    text = sprint.report()
    assert f"| {cat} (new) | 12 | 12 | 1 |" in text
    assert "12 of 120 laptop tests = 10%" in text
    assert (tmp_path / "reports" / f"sprint_{rec['id']:04d}.md").exists()
    # the next sprint avoids the categories just used
    # (unless fewer than 3 other categories have 20 tested ideas: then pick() reuses recent ones on purpose;
    # the live backlog shrinks as the archive moves rejects out, so this depends on the data)
    nxt = {p["category"] for p in sprint.pick(backlog.load(), [], history=sprint.load_log())}
    stats = sprint.category_stats(backlog.load(), [])
    usable = [k for k, v in stats.items() if k not in {"blend", "other"} and v["tested"] >= 20]
    others = [k for k in usable if k not in rec["categories"]]
    if len(others) >= sprint.cfg()["categories"]:
        assert not nxt & set(rec["categories"])
    else:   # fallback: as many as there are usable categories, up to the configured count
        assert len(nxt) == min(sprint.cfg()["categories"], len(usable))


def test_plan_replaces_a_category_with_nothing_left_to_vary(tmp_path, monkeypatch):
    monkeypatch.setattr(sprint, "LOG", tmp_path / "sprints.jsonl")
    monkeypatch.setattr(sprint, "DIR", tmp_path)
    bl = tmp_path / "backlog.jsonl"
    bl.write_text("".join(json.dumps(e) + "\n" for e in backlog.load()))
    monkeypatch.setattr(backlog, "FILE", bl)
    first = sprint.pick(backlog.load(), sprint.laptop_records(), history=[])[0]["category"]
    real = sprint.variants
    monkeypatch.setattr(sprint, "variants", lambda cat, *a, **k: [] if cat == first else real(cat, *a, **k))
    rec = sprint.plan(None, seed=5, per_category=5, save=False)
    assert first not in rec["categories"] and len(rec["categories"]) == 3
    assert all(rec["queued"][c]["daily"] + rec["queued"][c]["intraday"] > 0 for c in rec["categories"])


def test_fill_runs_laptop_parked_sprint_ideas_when_the_laptop_is_off(tmp_path, monkeypatch):
    # 2026-12-10: ~6,400 sprint ideas sat at priority 5 for the MacBook tester while it was off
    for st in ("candidates", "forward_test", "approved", "rejected"):
        (tmp_path / "strategies" / st).mkdir(parents=True)
    daily = [e for e in backlog.load() if not e.get("timeframe") and e["family"] != "blend"][:40]
    fresh = []
    for i, e in enumerate(daily):
        e = {k: v for k, v in e.items() if k not in ("result", "share", "hold_until", "share_until")}
        e.update(status="queued", priority=5 if i < 20 else 4, origin="sprint" if i < 20 else "autogen")
        fresh.append(e)
    parked = {e["name"] for e in fresh[:20]}
    monkeypatch.setattr(backlog, "LOG", tmp_path / "log.jsonl")
    monkeypatch.setattr(backlog, "STRATEGY_DIR", tmp_path / "strategies")
    for on, expect in ((False, 10), (True, 0)):
        bl = tmp_path / f"backlog_{on}.jsonl"
        bl.write_text("".join(json.dumps(e) + "\n" for e in fresh))
        monkeypatch.setattr(backlog, "FILE", bl)
        for p in (tmp_path / "strategies" / "candidates").glob("*.py"):
            p.unlink()
        added = set(backlog.fill(10, laptop_on=on))
        assert len(added) == 10
        assert len(added & parked) == expect


def _rand_market(cols, days=400, seed=5):
    from types import SimpleNamespace
    rng = np.random.default_rng(seed)
    common = rng.normal(0, 0.008, days)
    r = np.stack([common * (0.5 + 0.2 * i) + rng.normal(0, 0.006, days) for i in range(len(cols))], axis=1)
    idx = pd.bdate_range("2020-01-01", periods=days)
    return SimpleNamespace(close=pd.DataFrame(100 * np.exp(np.cumsum(r, axis=0)), index=idx, columns=cols))


def test_systemic_measures_match_their_definitions():
    cols = ["A", "B", "C", "D"]
    d = _rand_market(cols)
    r = d.close.pct_change()
    past, last = r.iloc[-101:-1], r.iloc[-1]
    dev = (last - past.mean()).values
    want = dev @ np.linalg.inv(past.cov().values) @ dev / 4
    assert sprint_families.turbulence(d, cols, 100).iloc[-1] == pytest.approx(want, rel=1e-2)   # small ridge
    ev = np.linalg.eigvalsh(r.iloc[-100:].cov().values)
    assert sprint_families.absorption_ratio(d, cols, 100, 1).iloc[-1] == pytest.approx(ev[-1] / ev.sum(), rel=1e-6)
    pool = np.sort(r.iloc[-50:].values.ravel())
    assert sprint_families.hill_tail(d, cols, 50, 0.05).iloc[-1] == pytest.approx(np.log(pool[:10] / pool[10]).mean())
    w = r.iloc[-120:]
    m = w["A"] - w["A"].mean()
    b = w["B"] - w["B"].mean()
    e = b - (b * m).mean() / (m ** 2).mean() * m
    want = (e * m ** 2).mean() / (np.sqrt((e ** 2).mean()) * (m ** 2).mean())
    assert sprint_families.coskewness(d, ["B"], "A", 120)["B"].iloc[-1] == pytest.approx(want, rel=1e-6)


def test_evolved_settings_that_used_to_crash_now_run(wide_market):
    for e in ({"family": "trend_and_vol", "symbols": ["SPY", "IEF"], "params": {"long_n": 88}},
              {"family": "canary_aa", "symbols": ["SPY", "QQQ", "EEM", "IEF", "SHY"],
               "params": {"risky": ["SPY", "QQQ", "SPY", "EEM"], "safe": ["SHY", "IEF", "SHY"], "top_k": 2}}):
        s = backlog.make_strategy({**e, "name": "t", "summary": "t", "trade_symbols": e["symbols"]})
        w = s.target(wide_market.subset(s.symbols))
        assert w.abs().sum(axis=1).max() <= 1 + 1e-9 and w.abs().sum().sum() > 0, e
