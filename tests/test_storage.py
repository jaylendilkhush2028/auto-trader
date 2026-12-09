import gzip
import json
from datetime import datetime, timezone

from autotrader import storage


def _write(path, lines):
    with gzip.open(path, "wt") as fh:
        for d in lines:
            fh.write(json.dumps(d) + "\n")


def _read(path):
    with gzip.open(path, "rt") as fh:
        return [json.loads(x) for x in fh]


def test_prune_strips_only_old_clear_rejects(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "ARCHIVE_DIR", tmp_path)
    rows = [{"name": "bad", "record": {"backtest": {"sharpe": 0.2}}, "result": {"stats": 1}},
            {"name": "good", "record": {"backtest": {"sharpe": 0.9}}, "result": {"stats": 1}}]
    _write(tmp_path / "20261101T000000Z.jsonl.gz", rows)
    _write(tmp_path / "20261208T000000Z.jsonl.gz", rows)
    now = datetime(2026, 12, 9, tzinfo=timezone.utc)
    out = storage.prune(30, 0.5, now)
    assert out == {"stripped": 1, "files": 1}
    old = {d["name"]: d for d in _read(tmp_path / "20261101T000000Z.jsonl.gz")}
    assert old["bad"]["result"] is None and old["bad"]["record"]["backtest"]["sharpe"] == 0.2
    assert old["good"]["result"] == {"stats": 1}
    assert all(d["result"] for d in _read(tmp_path / "20261208T000000Z.jsonl.gz"))


def test_tight_mode_at_90_percent_and_hysteresis(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "ARCHIVE_DIR", tmp_path)
    sent = []
    monkeypatch.setattr(storage, "_alert", lambda level, m, c: sent.append(level))
    pct = {"v": 92.0}
    monkeypatch.setattr(storage, "measure", lambda: {"limits": {}, "worst": "repo_mb", "pct": pct["v"]})
    pipe = {}
    assert storage.run(pipe)["mode"] == "tight" and sent == ["critical"]
    assert storage.archive_overrides(pipe)["keep_notable"] == storage.cfg()["tight"]["keep_notable"]
    storage.run(pipe)
    assert sent == ["critical"]          # one alert per day per level
    pct["v"] = 85.0
    assert storage.run(pipe)["mode"] == "tight"   # stays tight until under relax_pct
    pct["v"] = 70.0
    assert storage.run(pipe)["mode"] == "normal" and storage.archive_overrides(pipe) == {}


def test_measure_reports_limits():
    m = storage.measure()
    assert {"live_mb", "file_mb", "archive_mb"} <= set(m["limits"])
    assert m["limits"]["file_mb"]["file"]
