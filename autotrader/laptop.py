"""Nonstop strategy testing on Jaylen's MacBook, so research isn't capped by free GitHub Actions minutes.

    python -m autotrader laptop          (normally started by scripts/laptop.sh)

It only backtests: it never places orders, needs no Alpaca keys and tests daily-bar ideas (hourly / minute
ideas need Alpaca history, which the Actions pipeline has).

How it stays in step with the Actions pipeline:
- It reads research/backlog.jsonl and tests queued daily ideas from the END of the queue (Actions works from the
  front); when none are left it makes its own variations and blends with autogen. The tests and thresholds are
  pipeline.test_strategy, unchanged.
- It commits ONLY files under state/laptop/, which no workflow writes, so the two can't conflict.
- Each pipeline run calls `absorb()`: rejected queue ideas are marked done, and an idea that PASSED here goes to
  the front of the queue so Actions re-tests it before any forward test. Every laptop test counts as a trial in
  the luck check.

Saving (Jaylen, 2026-12-09: back up to GitHub every 10 minutes, then delete local copies): results collect in
data/laptop/ (git-ignored). Every `backup_minutes` they are committed and pushed; a local copy is deleted only
after GitHub's main branch is seen to hold the identical file.
"""
from __future__ import annotations

import gzip
import hashlib
import json
import math
import os
import random
import re
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

from . import backlog
from .config import ROOT, STATE_DIR, settings
from .evolve import signature

REL = "state/laptop"
SUMMARY = f"{REL}/summary.json"
KEEP = ("family", "symbols", "trade_symbols", "params", "overlays", "core_idea", "parent", "parents", "generation",
        "leverage", "origin", "source", "url", "why", "summary")


def cfg() -> dict:
    return {"workers": 4, "batch_size": 400, "backup_minutes": 10, "max_per_hour": 0, "retests_per_run": 20, "min_battery_pct": 40,
            "min_free_gb": 5, **settings().get("laptop", {})}


def log(msg: str) -> None:
    print(f"{datetime.now():%Y-%m-%d %H:%M:%S} {msg}", flush=True)


# ------------------------------------------------------------------ GitHub Actions side
def _batches() -> list[Path]:
    return sorted((STATE_DIR / "laptop" / "batches").glob("*.jsonl.gz"))


def _idea_key(e: dict) -> str:
    """Same grouping as backlog.idea_key, straight from a backlog entry."""
    parts = (e.get("params") or {}).get("parts", []) if e["family"] == "blend" else []
    return "+".join(sorted({p["family"] for p in parts})) or e["family"]


def absorb(pipe: dict) -> dict:
    """Called at the start of every pipeline run: fold new laptop results into the backlog."""
    out = {"files": 0, "tested": 0, "to_retest": []}
    done = pipe.get("laptop", {}).get("absorbed", "")
    new = [p for p in _batches() if p.name > done]
    if new:
        entries = backlog.load()
        by_name = {e["name"]: e for e in entries}
        sigs = {signature(e) for e in entries}
        next_id = max([e.get("id", 0) for e in entries] + [0]) + 1
        passed: list[dict] = []
        for p in new:
            for line in gzip.decompress(p.read_bytes()).decode().splitlines():
                r = json.loads(line)
                if r.get("error"):
                    continue
                out["tested"] += 1
                e = by_name.get(r["name"])
                if e is not None:
                    if e.get("status") != "queued":
                        continue               # Actions got to it first: its verdict stands
                    if r["passed"]:
                        passed.append(r)
                    else:
                        e.update(status="rejected", result=r["result"], tested_on="laptop")
                elif r["passed"] and r["sig"] not in sigs:
                    passed.append(r)
            out["files"] += 1
            done = p.name
        # Nonstop testing finds far more passes than there are forward-test slots, and most are near-copies. Only the
        # best few per run go to Actions, one per idea; the rest stay on record in state/laptop/batches.
        live = {_idea_key(e) for e in entries if e.get("priority") == -1 and e.get("status") in ("queued", "testing")
                or e.get("status") in ("forward testing", "approved", "passed tests, waiting for a slot")}
        for r in sorted(passed, key=lambda r: r["result"]["sharpe"], reverse=True):
            e = by_name.get(r["name"]) or {**r["idea"], "name": r["name"], "id": next_id, "status": "queued",
                                           "added": r["result"]["tested_at"][:10], "tested_on": "laptop"}
            key = _idea_key(e)
            if key in live or len(out["to_retest"]) >= cfg()["retests_per_run"]:
                continue
            live.add(key)
            e["priority"] = -1
            if e["name"] not in by_name:
                next_id += 1
                entries.append(e)
                by_name[e["name"]] = e
            out["to_retest"].append(e["name"])
        backlog.save(entries)
    summary = STATE_DIR / "laptop" / "summary.json"
    if summary.exists():
        pipe["laptop"] = {**json.loads(summary.read_text()), "absorbed": done}
    return out


# ------------------------------------------------------------------ testing
_W: tuple = ()


def _init(data, regimes) -> None:
    global _W
    _W = (data, regimes)


def _test(e: dict) -> dict:
    from . import state
    from .pipeline import test_strategy
    rec = {"name": e["name"], "sig": signature(e)}
    if e.get("origin_laptop"):
        rec["idea"] = {k: e[k] for k in KEEP if k in e}
    try:
        out = test_strategy(backlog.make_strategy(e), *_W, save=False)
    except Exception as exc:  # noqa: BLE001  one broken idea must not stop the tester
        return {**rec, "passed": False, "error": str(exc)[:200]}
    bt, mk = out["backtest"], out.get("market") or {}
    num = lambda x, n: round(x, n) if isinstance(x, (int, float)) and math.isfinite(x) else None  # noqa: E731
    rec["passed"] = out["passed"]
    if "idea" in rec and not rec["passed"]:       # rejects keep just the recipe (a blend: which ideas, how weighted)
        keep = ("family", "symbols", "trade_symbols", "params", "overlays", "parent")
        rec["idea"] = ({"family": "blend", "parents": e["parents"], "risk_parity": e["params"]["risk_parity"]}
                       if e["family"] == "blend" else {k: e[k] for k in keep if k in e})
    rec["result"] = {"sharpe": num(bt.get("sharpe"), 2) or 0, "max_drawdown": num(bt.get("max_drawdown"), 3) or 0,
                     "cagr": num(bt.get("cagr"), 4) or 0, "excess_cagr": num(mk.get("excess_cagr"), 4),
                     "trades": bt.get("trades"), "tests": {k: bool(v) for k, v in out["tests"].items()}, "dsr": None,
                     "tested_at": state.now()}
    return rec


def next_ideas(entries: list[dict], seen: set[str], have: set[str], n: int, seed: int) -> list[dict]:
    """Queued daily ideas from the back of the queue, then freshly generated ones. Never repeats an idea, and
    skips any idea with an ETF missing from the price data (it would be judged on the wrong portfolio)."""
    from . import autogen
    max_lev = settings().get("research_queue", {}).get("max_etf_leverage", 1)
    todo = [e for e in entries if e.get("status") == "queued" and not e.get("timeframe")
            and e.get("leverage", 1) <= max_lev and signature(e) not in seen and set(e["symbols"]) <= have]
    todo.sort(key=lambda e: (e.get("priority", 2), e.get("id", 0)), reverse=True)
    # 2-hour sprints: a new category's ideas wait for their hour (hold_until), then fill their share of every batch
    from .sprint import split_shared
    shared, others = split_shared(todo, n)
    todo = shared + others[:n - len(shared)]
    short = n - len(todo)
    if short > 0:
        used = seen | {signature(e) for e in entries}
        from . import ideaspace
        # half from the idea space (common ideas first, then slight adjustments; never one tested before)
        new = ideaspace.draw(entries=entries, seen=used, want={"daily": short // 2}, seed=seed, have=have)
        used |= {signature(e) for e in new}
        new += autogen.random_blends(short // 4, seed=seed, entries=entries, seen=used)
        new += autogen.refill(seed=seed, entries=entries, seen=used, want={"daily": short - len(new)})
        for e in new:
            if set(e["symbols"]) <= have:
                sig = signature(e)
                todo.append({**e, "name": f"lap_{sig}_{e['family']}", "origin": "laptop", "origin_laptop": True})
    return todo


# ------------------------------------------------------------------ saving to GitHub
def _git(*a: str, check: bool = True, text: bool = True):
    r = subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=text, timeout=900)
    if check and r.returncode:
        err = r.stderr if text else r.stderr.decode(errors="replace")
        raise RuntimeError(f"git {a[0]} failed: {err.strip()[-300:]}")
    return r


class Store:
    """Local spool: current.jsonl (being filled) -> pending/<time>.jsonl -> GitHub -> deleted."""

    def __init__(self, root: Path | None = None):
        self.root = root or ROOT / "data" / "laptop"
        self.pending = self.root / "pending"
        self.pending.mkdir(parents=True, exist_ok=True)
        self.current = self.root / "current.jsonl"
        self.seen_file = self.root / "seen.txt"     # 12-character fingerprints only, so ideas aren't repeated

    def add(self, recs: list[dict]) -> None:
        with self.current.open("a") as fh:
            fh.write("".join(json.dumps(r, separators=(",", ":"), default=str) + "\n" for r in recs))
            fh.flush()
            os.fsync(fh.fileno())
        with self.seen_file.open("a") as fh:
            fh.write("".join(r["sig"] + "\n" for r in recs))

    def seen(self) -> set[str]:
        """Fingerprints of everything tested here; rebuilt from GitHub if the local list is gone."""
        if not self.seen_file.exists():
            sigs = [json.loads(x)["sig"] for p in [*self.pending.glob("*.jsonl"), self.current] if p.exists()
                    for x in p.read_text().splitlines()]
            names = _git("ls-tree", "--name-only", "HEAD", f"{REL}/batches/").stdout.split()
            for n in names:
                raw = gzip.decompress(_git("show", f"HEAD:{n}", text=False).stdout)
                sigs += [json.loads(x)["sig"] for x in raw.decode().splitlines()]
            tmp = self.seen_file.with_suffix(".tmp")
            tmp.write_text("".join(s + "\n" for s in sigs))
            tmp.replace(self.seen_file)
        return set(self.seen_file.read_text().split())

    def backup(self) -> bool:
        """Commit + push everything waiting, check GitHub has it, then delete the local copies."""
        branch = _git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
        if branch != "main":
            raise RuntimeError(f"the tester's folder must be on main, not {branch}")
        if self.current.exists() and self.current.stat().st_size:
            self.current.rename(self.pending / f"{datetime.now(timezone.utc):%Y%m%dT%H%M%S}.jsonl")
        waiting = sorted(self.pending.glob("*.jsonl"))
        for p in waiting:
            self._commit(p)
        for i in range(5):
            _git("fetch", "-q", "origin", "main")
            r = _git("rebase", "-q", "--autostash", "origin/main", check=False)
            if r.returncode:
                _git("rebase", "--abort", check=False)
                raise RuntimeError(f"rebase failed: {r.stderr.strip()[-300:]}")
            if _git("rev-parse", "HEAD").stdout == _git("rev-parse", "origin/main").stdout:
                break
            if _git("push", "-q", "origin", "HEAD:main", check=False).returncode == 0:
                break
            time.sleep(5 * (i + 1))             # someone else pushed first: take theirs and try again
        _git("fetch", "-q", "origin", "main")
        saved = 0
        for p in waiting:
            rel = self._rel(p)
            want = hashlib.sha1(b"blob %d\0" % len(self._packed(p)) + self._packed(p)).hexdigest()
            got = _git("ls-tree", "origin/main", rel).stdout.split()
            if len(got) < 3 or got[2] != want:
                log(f"NOT on GitHub yet, keeping the local copy: {p.name}")
                continue
            p.unlink()
            saved += 1
        if saved and _git("config", "--get", "core.sparseCheckout", check=False).stdout.strip() == "true":
            _git("sparse-checkout", "reapply", check=False)   # drops the checked-out copies of saved batches
        if saved == len(waiting):
            self._trim_history()
        if waiting:
            log(f"backup: {saved} of {len(waiting)} result files confirmed on GitHub and deleted locally")
        return saved == len(waiting)

    def _trim_history(self) -> None:
        """Once a day, after a fully confirmed backup, drop old git history from this folder (it all lives on GitHub),
        so the copies of pushed results git itself keeps don't build up on the laptop."""
        mark = self.root / "trimmed"
        if mark.exists() and time.time() - mark.stat().st_mtime < 86400:
            return
        if _git("rev-parse", "HEAD").stdout != _git("rev-parse", "origin/main").stdout:
            return                                  # never while anything is unpushed
        for args in (("fetch", "-q", "--depth=1", "origin", "main"), ("reflog", "expire", "--expire=now", "--all"),
                     ("gc", "-q", "--prune=now")):
            if _git(*args, check=False).returncode:
                log(f"history trim skipped at git {args[0]}")
                return
        mark.touch()
        log("trimmed old git history from this folder (it is all on GitHub)")

    @staticmethod
    def _rel(p: Path) -> str:
        return f"{REL}/batches/{p.stem}.jsonl.gz"

    @staticmethod
    def _packed(p: Path) -> bytes:
        return gzip.compress(p.read_bytes(), 9, mtime=0)

    def _commit(self, p: Path) -> None:
        rel = self._rel(p)
        if _git("ls-tree", "HEAD", rel).stdout.strip():
            return                                # committed earlier, only the push is outstanding
        old = _git("show", f"HEAD:{SUMMARY}", check=False)
        s = json.loads(old.stdout) if old.returncode == 0 else {"trials": 0, "sharpe_sum": 0.0, "sharpe_sq": 0.0,
                                                                "passed": 0, "best": []}
        recs = [json.loads(x) for x in p.read_text().splitlines()]
        good = [r for r in recs if not r.get("error")]
        sh = [r["result"]["sharpe"] for r in good]
        s["trials"] += len(good)
        s["sharpe_sum"] = round(s["sharpe_sum"] + sum(sh), 4)
        s["sharpe_sq"] = round(s["sharpe_sq"] + sum(x * x for x in sh), 4)
        s["passed"] += sum(r["passed"] for r in good)
        best = s["best"] + [{"name": r["name"], "passed": r["passed"], **r["result"]} for r in good]
        s["best"] = sorted(best, key=lambda x: (x["passed"], sum(x["tests"].values()), x["sharpe"]), reverse=True)[:25]
        s["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        for r, data in ((rel, self._packed(p)), (SUMMARY, (json.dumps(s, indent=1) + "\n").encode())):
            (ROOT / r).parent.mkdir(parents=True, exist_ok=True)
            (ROOT / r).write_bytes(data)
        _git("add", "--sparse", rel, SUMMARY)
        _git("commit", "-q", "-m", f"laptop: {len(good)} strategies tested [skip ci]", "--", rel, SUMMARY)


# ------------------------------------------------------------------ the loop
def power_ok(min_pct: int, text: str | None = None, paused: bool = False) -> bool:
    """Enough battery left, plugged in or not: on 2026-12-09 a charger too weak for the load let the battery run down
    to 1% while plugged in, and the Mac shut itself down. Once paused, it waits for 10 points more before resuming."""
    if text is None:
        try:
            text = subprocess.run(["pmset", "-g", "batt"], capture_output=True, text=True, timeout=10).stdout
        except OSError:
            return True
    m = re.search(r"(\d+)%", text)
    return not m or "InternalBattery" not in text or int(m.group(1)) >= min_pct + (10 if paused else 0)


def _code_version() -> str:
    return _git("rev-parse", "HEAD:autotrader", "HEAD:config", "HEAD:requirements.txt").stdout


def _load_data(entries: list[dict]):
    import pandas as pd
    from .data import load_bars
    from .regime import classify
    from .strategy import MarketData
    c = settings()
    bench = c["universe"]["benchmark"]
    syms = set(c["universe"]["symbols"]) | {bench} | {s for e in entries if not e.get("timeframe") for s in e["symbols"]}
    from .autogen import EQUITY, SAFE
    data = MarketData.from_bars(load_bars(sorted(syms | set(EQUITY) | set(SAFE))))
    if bench not in data.close or (pd.Timestamp.now() - data.close[bench].dropna().index[-1]).days > 6:
        raise RuntimeError("price data is missing or out of date")
    return data, classify(data.close[bench])


def run(max_batches: int | None = None, sync: bool = True) -> None:
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    c, store = cfg(), Store()
    workers = max(1, min(c["workers"], (os.cpu_count() or 2) // 2))
    if sync:
        store.backup()                            # also sends anything left over from before a restart
    version, last_backup, last_saved = _code_version(), time.time(), time.time()
    seen, entries = store.seen(), backlog.load()
    day, data, pool, batches, paused = None, None, None, 0, ""
    log(f"testing with {workers} workers; {len(seen)} ideas already tested on this laptop")
    while max_batches is None or batches < max_batches:
        if sync and time.time() - last_backup >= c["backup_minutes"] * 60:
            last_backup = time.time()
            try:
                if store.backup():
                    last_saved = time.time()
                entries = backlog.load()
            except (RuntimeError, OSError, subprocess.SubprocessError) as exc:
                log(f"backup failed, results kept here and retried: {exc}")
                last_backup = time.time() - c["backup_minutes"] * 60 + 300     # again in 5 minutes
            if _code_version() != version:
                log("the code changed on GitHub: restarting to use it")
                break
        today = f"{datetime.now():%Y-%m-%d}"
        if today != day:
            if pool:
                pool.shutdown()
            data, regimes = _load_data(entries)   # fresh prices once a day
            pool = ProcessPoolExecutor(workers, mp_context=get_context("spawn"), initializer=_init,
                                       initargs=(data, regimes))
            day = today
        why = ("battery is low: waiting for it to charge" if not power_ok(c["min_battery_pct"], paused=paused.startswith("battery")) else
               "disk is nearly full" if shutil.disk_usage(ROOT).free < c["min_free_gb"] * 1e9 else
               "GitHub hasn't confirmed a backup for 6 hours" if time.time() - last_saved > 6 * 3600 else "")
        if why != paused:
            log(f"paused: {why}" if why else "continuing")
            paused = why
        if why:
            time.sleep(60)
            continue
        t0 = time.time()
        ideas = next_ideas(entries, seen, set(data.close.columns), c["batch_size"], random.SystemRandom().getrandbits(32))
        if not ideas:
            log("no new ideas right now; trying again in 10 minutes")
            time.sleep(600)
            continue
        recs = list(pool.map(_test, ideas, chunksize=10))
        store.add(recs)
        seen |= {r["sig"] for r in recs}
        batches += 1
        log(f"tested {len(recs)} in {time.time() - t0:.0f}s: {sum(r['passed'] for r in recs)} passed, "
            f"{sum('error' in r for r in recs)} errors; {len(seen)} so far")
        if max_batches is None and c["max_per_hour"]:   # optional steady pace
            time.sleep(max(0.0, 3600 * len(recs) / c["max_per_hour"] - (time.time() - t0)))
    if pool:
        pool.shutdown()
