import gzip

from autotrader import archive


def test_rotate_logs_keeps_newest_lines(tmp_path, monkeypatch):
    log = tmp_path / "log.jsonl"
    log.write_text("".join(f'{{"name": "x{i}"}}\n' for i in range(1000)))
    monkeypatch.setattr(archive, "ROTATED_LOGS", [log])
    monkeypatch.setattr(archive, "LOG_ARCHIVE_DIR", tmp_path / "log_archive")
    monkeypatch.setattr(archive, "ROOT", tmp_path)
    assert archive.rotate_logs(max_mb=1, keep_lines=10) == {}  # under the limit: untouched
    out = archive.rotate_logs(max_mb=0.001, keep_lines=10)
    assert out["log.jsonl"]["moved"] == 990 and out["log.jsonl"]["kept"] == 10
    assert log.read_text().splitlines()[0] == '{"name": "x990"}'
    gz = list((tmp_path / "log_archive").glob("*.jsonl.gz"))
    assert len(gz) == 1
    with gzip.open(gz[0], "rt") as fh:
        old = fh.read().splitlines()
    assert len(old) == 990 and old[-1] == '{"name": "x989"}'
