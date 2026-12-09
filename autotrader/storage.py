"""Storage watch: measure every storage limit the project lives under and act before one is hit.

Limits (`storage:` in config/settings.yaml):
- repo_mb: the GitHub repository with its history (GitHub asks for under 1 GB and strongly under 5 GB).
- live_mb: files committed now under state/, research/ and strategies/ (what every checkout downloads).
- file_mb: the biggest single committed file (GitHub refuses files over 100 MB).
- archive_mb: state/archive/ (compressed per-run files of rejected ideas).

Each run (start of archive step) works out the fullest limit as a percentage:
- under `warn_pct` (75): normal. Every run strips full results from archived clear rejects
  (Sharpe < `prune_sharpe`) older than `prune_days` (30). Their backlog entry and record stay, so duplicate
  checks and the deflated-Sharpe trial count are unchanged.
- `warn_pct` to `critical_pct`: one heads-up alert per day.
- at `critical_pct` (90) or more: TIGHT mode. Archive keeps far fewer live rejects (`tight` settings), pruning
  covers rejects with Sharpe < `tight.prune_sharpe` older than `tight.prune_days`, and Jaylen gets an alert
  saying which limit is close and what needs him (if anything). Tight mode lasts until usage is below
  `relax_pct` (80). Testing never stops because of storage.
"""
from __future__ import annotations

import gzip
import json
import os
import subprocess
import urllib.request
from datetime import datetime, timedelta, timezone

from .config import ROOT, STATE_DIR, settings

ARCHIVE_DIR = STATE_DIR / "archive"
DEFAULTS = {"repo_mb": 2000, "live_mb": 600, "file_mb": 100, "archive_mb": 600,
            "warn_pct": 75, "critical_pct": 90, "relax_pct": 80,
            "prune_days": 30, "prune_sharpe": 0.5,
            "tight": {"keep_notable": 500, "keep_per_bucket": 100, "prune_days": 7, "prune_sharpe": 0.8}}
LIVE_DIRS = ("state", "research", "strategies")


def cfg() -> dict:
    c = {**DEFAULTS, **(settings().get("storage") or {})}
    c["tight"] = {**DEFAULTS["tight"], **(c.get("tight") or {})}
    return c


def _repo_mb() -> float | None:
    """GitHub's own size for the repo (history included), else the local pack size."""
    repo, token = os.environ.get("GITHUB_REPOSITORY"), os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if repo and token:
        try:
            req = urllib.request.Request(f"https://api.github.com/repos/{repo}",
                                         headers={"Authorization": f"Bearer {token}", "User-Agent": "auto-trader"})
            with urllib.request.urlopen(req, timeout=15) as r:
                return json.load(r)["size"] / 1024
        except Exception as exc:
            print(f"[storage] GitHub size lookup failed: {type(exc).__name__}")
    try:
        out = subprocess.run(["git", "count-objects", "-v"], cwd=ROOT, capture_output=True, text=True, timeout=30).stdout
        kb = {k: int(v) for k, v in (ln.split(": ") for ln in out.splitlines() if ": " in ln) if v.isdigit()}
        if not kb:
            return None
        return (kb.get("size-pack", 0) + kb.get("size", 0)) / 1024
    except Exception:
        return None


def _tracked() -> list[tuple[str, int]]:
    """(path, bytes) of committed-or-staged files under the live dirs; falls back to walking the dirs."""
    try:
        out = subprocess.run(["git", "ls-files", "-z", *LIVE_DIRS], cwd=ROOT, capture_output=True, timeout=60).stdout
        paths = [p for p in out.decode().split("\0") if p]
    except Exception:
        paths = []
    if not paths:
        paths = [str(p.relative_to(ROOT)) for d in LIVE_DIRS for p in (ROOT / d).rglob("*") if p.is_file()]
    res = []
    for p in paths:
        f = ROOT / p
        if f.is_file():
            res.append((p, f.stat().st_size))
    return res


def measure() -> dict:
    c = cfg()
    files = _tracked()
    mb = 1024 * 1024
    big = max(files, key=lambda x: x[1], default=("", 0))
    arch = sum(f.stat().st_size for f in ARCHIVE_DIR.glob("*.jsonl.gz")) if ARCHIVE_DIR.exists() else 0
    repo = _repo_mb()
    used = {"repo_mb": repo, "live_mb": sum(s for _, s in files) / mb, "file_mb": big[1] / mb,
            "archive_mb": arch / mb}
    limits = {}
    for k, v in used.items():
        if v is None:
            continue
        limits[k] = {"used": round(v, 1), "limit": c[k], "pct": round(100 * v / c[k], 1)}
    limits.get("file_mb", {})["file"] = big[0]
    worst = max(limits.items(), key=lambda kv: kv[1]["pct"], default=(None, {"pct": 0}))
    return {"limits": limits, "worst": worst[0], "pct": worst[1]["pct"]}


def prune(days: int, below_sharpe: float, now: datetime | None = None) -> dict:
    """Strip the full result from archived ideas older than `days` with Sharpe < `below_sharpe`.

    The backlog entry and pipeline record stay in the archive line (names, signatures, Sharpe, reasons), and the
    TSV index and trial sums are untouched, so nothing is ever re-tested and the luck check stays exact."""
    now = now or datetime.now(timezone.utc)
    cutoff = (now - timedelta(days=days)).strftime("%Y%m%dT%H%M%SZ")
    stripped = files = 0
    if not ARCHIVE_DIR.exists():
        return {"stripped": 0, "files": 0}
    for path in sorted(ARCHIVE_DIR.glob("*.jsonl.gz")):
        if path.name[:16] >= cutoff:
            continue
        with gzip.open(path, "rt", encoding="utf-8") as fh:
            lines = [json.loads(x) for x in fh if x.strip()]
        n = 0
        for d in lines:
            sr = ((d.get("record") or {}).get("backtest") or {}).get("sharpe")
            if d.get("result") is not None and (sr is None or sr < below_sharpe):
                d["result"] = None
                d["pruned"] = now.strftime("%Y-%m-%d")
                n += 1
        if n:
            tmp = path.with_suffix(".tmp")
            with gzip.open(tmp, "wt", encoding="utf-8") as fh:
                for d in lines:
                    fh.write(json.dumps(d, default=str) + "\n")
            tmp.replace(path)
            stripped += n
            files += 1
    return {"stripped": stripped, "files": files}


def archive_overrides(pipe: dict) -> dict:
    """Settings archive.run should use this run (tight mode keeps fewer live rejects)."""
    st = pipe.get("storage") or {}
    if st.get("mode") == "tight":
        t = cfg()["tight"]
        return {"keep_notable": t["keep_notable"], "keep_per_bucket": t["keep_per_bucket"]}
    return {}


def _alert(level: str, m: dict, c: dict) -> None:
    from . import alerts
    lim = m["limits"].get(m["worst"], {})
    what = {"repo_mb": "GitHub repo (with history)", "live_mb": "committed state files",
            "file_mb": "biggest single file", "archive_mb": "archive of rejected ideas"}.get(m["worst"], m["worst"])
    lines = [f"{what}: {lim.get('used')} of {lim.get('limit')} MB ({m['pct']}%)."]
    if level == "critical":
        lines.append("Tight mode is on: fewer rejects kept live and old reject details pruned harder. Testing keeps going.")
        if m["worst"] == "repo_mb":
            lines.append("Repo history only shrinks with an offload to Cloudflare R2 or a history reset; Claude will ask you before either.")
    alerts.safe(alerts.send, f"{'🟥' if level == 'critical' else '🟨'} Storage {m['pct']}% full", lines)


def run(pipe: dict, now: datetime | None = None) -> dict:
    """Measure, set the mode, prune, alert. Never raises into the pipeline."""
    c = cfg()
    now = now or datetime.now(timezone.utc)
    st = pipe.setdefault("storage", {"mode": "normal"})
    m = measure()
    pct = m["pct"]
    if pct >= c["critical_pct"]:
        mode = "tight"
    elif st.get("mode") == "tight" and pct >= c["relax_pct"]:
        mode = "tight"
    else:
        mode = "normal"
    level = "critical" if pct >= c["critical_pct"] else "warn" if pct >= c["warn_pct"] else "ok"
    t = c["tight"] if mode == "tight" else c
    pr = prune(t["prune_days"], t["prune_sharpe"], now)
    today = now.strftime("%Y-%m-%d")
    alerted = False
    if level != "ok" and (st.get("alerted") != f"{today}:{level}" or (level == "critical" and st.get("mode") != "tight")):
        _alert(level, m, c)
        st["alerted"] = f"{today}:{level}"
        alerted = True
    st.update({"mode": mode, "level": level, "pct": pct, "worst": m["worst"], "limits": m["limits"],
               "pruned_last_run": pr, "checked": now.strftime("%Y-%m-%dT%H:%M:%SZ")})
    st["pruned_total"] = st.get("pruned_total", 0) + pr["stripped"]
    return {"mode": mode, "level": level, "pct": pct, "pruned": pr["stripped"], "alerted": alerted}
