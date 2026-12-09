import json
import subprocess

import numpy as np
import pytest

from autotrader import backlog, laptop, multiple_testing
from autotrader.evolve import signature

DAILY = [e for e in backlog.load() if not e.get("timeframe") and e["family"] != "blend"]


def _rec(e, passed=False, sharpe=0.5, idea=False):
    r = {"name": e["name"], "sig": signature(e), "passed": passed,
         "result": {"sharpe": sharpe, "max_drawdown": -0.1, "cagr": 0.1, "excess_cagr": 0.01, "trades": 120,
                    "tests": {"backtest": passed}, "dsr": None, "tested_at": "2026-12-09T03:00:00Z"}}
    if idea:
        r["idea"] = {k: e[k] for k in laptop.KEEP if k in e}
    return r


def _git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout


@pytest.fixture
def repo(tmp_path, monkeypatch):
    """A laptop clone plus the 'GitHub' it pushes to."""
    hub, work = tmp_path / "hub.git", tmp_path / "work"
    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(hub)], check=True)
    subprocess.run(["git", "clone", "-q", str(hub), str(work)], check=True, capture_output=True)
    _git(work, "checkout", "-q", "-B", "main")
    for k, v in (("user.name", "t"), ("user.email", "t@example.com")):
        _git(work, "config", k, v)
    (work / ".gitignore").write_text("data/\n")
    _git(work, "add", ".")
    _git(work, "commit", "-q", "-m", "start")
    _git(work, "push", "-q", "origin", "main")
    monkeypatch.setattr(laptop, "ROOT", work)
    monkeypatch.setattr(laptop.time, "sleep", lambda s: None)
    return hub, work


def test_backup_pushes_then_deletes_local_copy(repo, tmp_path):
    hub, work = repo
    other = tmp_path / "actions"                         # Actions pushes to main in between
    subprocess.run(["git", "clone", "-q", str(hub), str(other)], check=True)
    (other / "x.txt").write_text("pipeline result")
    _git(other, "add", ".")
    _git(other, "-c", "user.name=a", "-c", "user.email=a@example.com", "commit", "-q", "-m", "pipeline")
    _git(other, "push", "-q", "origin", "HEAD:main")
    st = laptop.Store()
    st.add([_rec(e) for e in DAILY[:5]])
    assert st.backup()
    assert not st.current.exists() and not list(st.pending.iterdir())
    files = _git(hub, "ls-tree", "-r", "--name-only", "main").split()
    assert "x.txt" in files and laptop.SUMMARY in files
    assert sum(f.endswith(".jsonl.gz") for f in files) == 1
    assert json.loads(_git(hub, "show", f"main:{laptop.SUMMARY}"))["trials"] == 5
    st.seen_file.unlink()                                # the fingerprint list can be rebuilt from GitHub
    assert st.seen() == {signature(e) for e in DAILY[:5]}


def test_nothing_is_deleted_when_the_push_fails(repo):
    hub, work = repo
    st = laptop.Store()
    st.add([_rec(e) for e in DAILY[:3]])
    hook = hub / "hooks" / "pre-receive"
    hook.write_text("#!/bin/sh\nexit 1\n")
    hook.chmod(0o755)
    assert not st.backup()
    assert len(list(st.pending.iterdir())) == 1
    hook.unlink()
    assert st.backup()                                   # retried later: saved once, counted once
    assert not list(st.pending.iterdir())
    assert json.loads(_git(hub, "show", f"main:{laptop.SUMMARY}"))["trials"] == 3


def test_absorb_updates_backlog(tmp_path, monkeypatch):
    import gzip
    # one idea per rule: absorb() sends at most one pass per rule to Actions
    uniq = list({e["family"]: e for e in reversed(DAILY)}.values())[::-1]
    a, b, c = ({**{k: v for k, v in e.items() if k not in ("result", "priority")}, "status": s}
               for e, s in zip(uniq[:3], ("queued", "queued", "testing")))
    new = {**uniq[3], "name": "lap_x"}
    bl = tmp_path / "backlog.jsonl"
    bl.write_text("".join(json.dumps(e) + "\n" for e in (a, b, c)))
    monkeypatch.setattr(backlog, "FILE", bl)
    monkeypatch.setattr(laptop, "STATE_DIR", tmp_path)
    (tmp_path / "laptop" / "batches").mkdir(parents=True)
    recs = [_rec(a), _rec(b, passed=True), _rec(c), _rec(new, passed=True, idea=True),
            _rec({**uniq[4], "name": "lap_y"}, idea=True)]
    (tmp_path / "laptop" / "batches" / "20261209T030000.jsonl.gz").write_bytes(
        gzip.compress("\n".join(json.dumps(r) for r in recs).encode()))
    (tmp_path / "laptop" / "summary.json").write_text(json.dumps({"trials": 5, "sharpe_sum": 2.5, "sharpe_sq": 1.25}))
    pipe = {"strategies": {}}
    assert laptop.absorb(pipe)["to_retest"] == [b["name"], "lap_x"]
    out = {e["name"]: e for e in backlog.load()}
    assert out[a["name"]]["status"] == "rejected" and out[a["name"]]["result"]["sharpe"] == 0.5
    assert out[b["name"]]["status"] == "queued" and out[b["name"]]["priority"] == -1   # Actions re-tests passes
    assert out[c["name"]]["status"] == "testing" and "lap_y" not in out
    assert out["lap_x"]["status"] == "queued" and out["lap_x"]["source"]
    assert laptop.absorb(pipe)["files"] == 0             # each file once


def test_absorb_sends_only_the_best_pass_per_idea(tmp_path, monkeypatch):
    import gzip
    bl = tmp_path / "backlog.jsonl"
    bl.write_text(json.dumps({**DAILY[0], "status": "rejected", "priority": 2}) + "\n")
    monkeypatch.setattr(backlog, "FILE", bl)
    monkeypatch.setattr(laptop, "STATE_DIR", tmp_path)
    monkeypatch.setattr(laptop, "cfg", lambda: {"retests_per_run": 3})
    fams = list(dict.fromkeys(e["family"] for e in DAILY))[:5]
    ideas = [next(e for e in DAILY[1:] if e["family"] == f) for f in fams]
    recs = [_rec({**e, "name": f"lap_{i}_{j}", "params": {"v": i * 10 + j}}, passed=True, sharpe=1 + i / 10 + j / 100,
                 idea=True) for i, e in enumerate(ideas) for j in range(4)]
    (tmp_path / "laptop" / "batches").mkdir(parents=True)
    (tmp_path / "laptop" / "batches" / "20261209T030000.jsonl.gz").write_bytes(
        gzip.compress("\n".join(json.dumps(r) for r in recs).encode()))
    assert laptop.absorb({"strategies": {}})["to_retest"] == ["lap_4_3", "lap_3_3", "lap_2_3"]
    ids = [e["id"] for e in backlog.load()]
    assert len(ids) == 4 == len(set(ids))


def test_laptop_trials_count_in_luck_check():
    rng = np.random.default_rng(0)
    sh = rng.normal(0.4, 0.3, 300)
    recs = lambda xs: {f"s{i}": {"backtest": {"days": 4000, "sharpe": float(x)}} for i, x in enumerate(xs)}  # noqa: E731
    every = {"strategies": recs(sh)}
    split = {"strategies": recs(sh[:100]), "laptop": {"trials": 200, "sharpe_sum": float(sh[100:].sum()),
                                                      "sharpe_sq": float((sh[100:] ** 2).sum())}}
    x, y = multiple_testing.annotate(every), multiple_testing.annotate(split)
    assert x["trials"] == y["trials"] == 300
    assert x["sharpe_needed_to_beat_luck"] == y["sharpe_needed_to_beat_luck"]
    s0 = every["strategies"]["s0"]
    assert s0["dsr"] == round(multiple_testing.deflated_sharpe(float(sh[0]), 4000, 0.0, 3.0, 300, list(sh)), 4)


def test_next_ideas_never_repeats():
    pool = [{**e, "status": "rejected", "result": {"sharpe": 0.8, "excess_cagr": 0.01, "max_drawdown": -0.2}}
            for e in DAILY[:: max(1, len(DAILY) // 60)]]
    queued = {**DAILY[1], "name": "q", "status": "queued", "priority": 2, "params": {}, "leverage": 1}
    entries = pool + [queued]
    have = {s for e in backlog.load() for s in e["symbols"]}
    first = laptop.next_ideas(entries, set(), have, 20, seed=1)
    assert first[0]["name"] == "q" and len(first) > 10
    seen = {signature(e) for e in first}
    assert len(seen) == len(first)
    again = laptop.next_ideas(entries, seen, have, 20, seed=1)
    assert again and not seen & {signature(e) for e in again}


def test_power_rule():
    assert not laptop.power_ok(40, "Now drawing from 'AC Power'\n -InternalBattery-0 (id=1)\t10%; charging")
    assert not laptop.power_ok(40, "Now drawing from 'AC Power'\n -InternalBattery-0 (id=1)\t45%; charging", paused=True)
    assert laptop.power_ok(40, "Now drawing from 'AC Power'\n -InternalBattery-0 (id=1)\t50%; charging", paused=True)
    assert laptop.power_ok(40, "Now drawing from 'AC Power'\n")          # a Mac without a battery
    assert laptop.power_ok(40, "Now drawing from 'Battery Power'\n -InternalBattery-0 (id=1)\t75%; discharging")
    assert not laptop.power_ok(40, "Now drawing from 'Battery Power'\n -InternalBattery-0 (id=1)\t39%; discharging")
