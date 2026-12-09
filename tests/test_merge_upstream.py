"""Pushing pipeline results keeps both sides: the pipeline's verdicts and other writers' new ideas."""
import json
import subprocess

from autotrader import merge_upstream


def _git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def _write(path, entries):
    path.write_text("".join(json.dumps(e) + "\n" for e in entries))


def test_merge_adds_back_other_writers_ideas(tmp_path, monkeypatch):
    r = tmp_path
    _git(r, "init", "-q", "-b", "main")
    _git(r, "config", "user.email", "a@b")
    _git(r, "config", "user.name", "a")
    (r / "research").mkdir()
    bl = r / "research" / "backlog.jsonl"
    _write(bl, [{"id": i, "name": f"n{i}", "status": "queued"} for i in range(5)])
    (r / "research" / "log.jsonl").write_text('{"a": 1}\n')
    _git(r, "add", "-A")
    _git(r, "commit", "-qm", "base")
    base = _git(r, "rev-parse", "HEAD")
    # another writer (a research sprint) adds ideas and a log line
    _write(bl, [{"id": i, "name": f"n{i}", "status": "queued"} for i in range(5)]
           + [{"id": 5, "name": "sp1", "status": "queued"}, {"id": 6, "name": "sp2", "status": "queued"}])
    (r / "research" / "log.jsonl").write_text('{"a": 1}\n{"sprint": 1}\n')
    _git(r, "commit", "-qam", "sprint")
    upstream = _git(r, "rev-parse", "HEAD")
    # the pipeline's version (its commit won the rebase): verdicts, one idea archived away, new ideas with ids 5-6
    _write(bl, [{"id": i, "name": f"n{i}", "status": "rejected"} for i in range(1, 5)]
           + [{"id": 5, "name": "ix5", "status": "queued"}, {"id": 6, "name": "ix6", "status": "queued"}])
    (r / "research" / "log.jsonl").write_text('{"a": 1}\n{"pipeline": 1}\n')
    monkeypatch.setattr(merge_upstream, "ROOT", r)
    rep = merge_upstream.merge(base, upstream)
    assert rep["research/backlog.jsonl"] == 2 and rep["research/log.jsonl"] == 1
    es = [json.loads(x) for x in bl.read_text().splitlines()]
    names = [e["name"] for e in es]
    assert "n0" not in names                      # archived by the pipeline: not resurrected
    assert {"sp1", "sp2", "ix5", "ix6"} <= set(names)
    assert all(e["status"] == "rejected" for e in es if e["name"].startswith("n"))
    ids = [e["id"] for e in es]
    assert len(ids) == len(set(ids))
    assert (r / "research" / "log.jsonl").read_text().count("\n") == 3
