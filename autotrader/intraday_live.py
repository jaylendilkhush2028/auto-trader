"""Intraday forward testing: run every bar during the session and keep each intraday strategy's own
virtual $100k account up to date (state/intraday_ledger.json).

    python -m autotrader intraday            # one pass (GitHub Actions runs this every hour)
    python -m autotrader intraday --loop     # stay up through the session, one pass per bar
    python -m autotrader intraday --forever --sync
                                             # on your own computer: every market day, one pass per
                                             # bar, pulling strategy changes from GitHub and pushing
                                             # the accounts back after each pass

Fills are whole shares at the latest completed bar's close, with the intraday cost model
(commission + half spread + slippage + fees). Strategies with flat_overnight are closed at the
session's closing price; a pass that runs after the close (or the next morning, if the evening run
was missed) flattens anything still open at that close. No broker orders are sent: paper accounts
are virtual, exactly like the daily forward tests."""
from __future__ import annotations

import subprocess
import time
from datetime import datetime
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd

from . import intraday, ledger, state
from .config import settings
from .indicators import nyse_holidays
from .strategy import MarketData, discover

NY = ZoneInfo("America/New_York")
RUNS_FILE = "intraday_runs.json"


def now_ny() -> pd.Timestamp:
    return pd.Timestamp(datetime.now(NY)).tz_localize(None)


def is_trading_day(ts: pd.Timestamp) -> bool:
    d = ts.normalize()
    return d.weekday() < 5 and d not in nyse_holidays(str(d.year - 1), str(d.year + 1))


def session_open_now(ts: pd.Timestamp) -> bool:
    m = ts.hour * 60 + ts.minute
    return is_trading_day(ts) and 570 <= m < 960


def strategies() -> list[tuple[str, object]]:
    return [(st, s) for st in ("forward_test", "approved") for _, s in discover(st) if intraday.is_intraday(s)]


def run_once(now: pd.Timestamp | None = None, bars_fn=None) -> dict:
    now = now or now_ny()
    bars_fn = bars_fn or intraday.latest_bars
    cfg = settings()
    log = {"at": state.now(), "ny_time": str(now), "trades": [], "notes": []}
    strats = strategies()
    led = ledger.load(ledger.INTRADAY_FILE)
    live_names = {s.name for _, s in strats}
    for name in [n for n in led["sleeves"] if n not in live_names]:
        led["sleeves"].pop(name)                      # pulled out by the pipeline: close the account
        log["notes"].append(f"closed account of {name} (no longer forward testing / approved)")
    if not strats:
        log["notes"].append("no intraday strategies forward testing")
        if log["notes"][:-1]:
            ledger.save(led, ledger.INTRADAY_FILE)
        return log
    capital = cfg["forward_test"].get("virtual_capital", cfg["account"]["starting_capital"])

    by_tf: dict[str, list] = {}
    for st, s in strats:
        by_tf.setdefault(intraday.timeframe_of(s), []).append((st, s))
    for tf, group in by_tf.items():
        syms = sorted({x for _, s in group for x in s.symbols})
        try:
            bars = bars_fn(syms, tf)
        except Exception as exc:
            log["notes"].append(f"{tf}: data error {exc}")
            continue
        step = pd.Timedelta(minutes=intraday.MINUTES[tf])
        def done(ix):  # completed bars only (the last bar of the day ends at 16:00 even if shorter)
            close = ix.normalize() + pd.Timedelta(minutes=960)
            end = (ix + step).where(ix + step < close, close)
            return np.asarray(end <= now)
        bars = {k: v[done(v.index)] for k, v in bars.items()}
        bars = {k: v for k, v in bars.items() if len(v)}
        if not bars:
            log["notes"].append(f"{tf}: no completed bars yet")
            continue
        data = MarketData.from_bars(bars)
        last_ts = data.close.index[-1]
        session_over = last_ts.normalize() < now.normalize() or now.hour * 60 + now.minute >= 960
        prices = {k: float(v) for k, v in data.close.iloc[-1].items() if pd.notna(v)}
        day = str(last_ts.date())
        for st, s in group:
            if s.name not in led["sleeves"]:
                if session_over and not session_open_now(now):
                    continue                          # open new accounts during a session
                ledger.open_sleeve(led, s.name, capital, "forward_test" if st == "forward_test" else "approved")
            sl = led["sleeves"][s.name]
            try:
                w = intraday.intraday_target(s, data.subset(s.symbols)).iloc[-1]
                target = {k: float(v) for k, v in w.items() if abs(v) > 1e-6}
            except Exception as exc:
                log["notes"].append(f"{s.name}: signal error {exc}")
                continue
            if session_over and getattr(s, "flat_overnight", True):
                target = {}                           # market-on-close: flat at the session's close
            names = set(target) | set(sl["positions"])
            bps = max((intraday.cost_bps(x) for x in names), default=0.0)
            before = dict(sl["positions"])
            eq = ledger.rebalance(sl, target, prices, day, cost_bps=bps)
            if sl["positions"] != before:
                log["trades"].append({"strategy": s.name, "bar": str(last_ts), "from": before,
                                      "to": sl["positions"], "equity": round(eq, 2)})
            sl["last_bar"] = str(last_ts)
    ledger.save(led, ledger.INTRADAY_FILE)
    runs = state.read(RUNS_FILE, [])
    runs.append({k: log[k] for k in ("at", "ny_time", "notes")} | {"trades": len(log["trades"])})
    state.write(RUNS_FILE, runs[-300:])
    return log


def git_sync(push: bool, message: str = "intraday: accounts (local runner)") -> None:
    """Pull the latest strategies/state from GitHub; optionally commit + push the intraday accounts."""
    from .config import ROOT
    git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True)
    if push:
        git("add", "state/" + ledger.INTRADAY_FILE, "state/" + RUNS_FILE)
        if git("diff", "--cached", "--quiet").returncode != 0:
            git("commit", "-m", message + " [skip ci]")
    for i in range(4):
        pull = git("pull", "--rebase", "origin", "main")
        if pull.returncode != 0:
            git("rebase", "--abort")
            print(f"[intraday] git pull failed: {pull.stderr.strip()[:200]}")
            time.sleep(5 * (i + 1))
            continue
        if not push or git("push", "origin", "HEAD:main").returncode == 0:
            return
        time.sleep(5 * (i + 1))
    print("[intraday] could not sync with GitHub this pass; will retry next bar")


def _pass(now: pd.Timestamp, sync: bool) -> None:
    if sync:
        git_sync(push=False)
        from .config import settings as _s
        _s.cache_clear()
    print(run_once(now))
    if sync:
        git_sync(push=True)


def loop(max_hours: float = 7.0, sync: bool = False) -> None:
    """One pass per bar of the finest timeframe in use, until the session (plus the closing pass) ends."""
    t0 = time.time()
    while time.time() - t0 < max_hours * 3600:
        strats = strategies()
        if not strats:
            print("[intraday] nothing to run")
            return
        step = min(intraday.MINUTES[intraday.timeframe_of(s)] for _, s in strats)
        now = now_ny()
        m = now.hour * 60 + now.minute
        if not is_trading_day(now) or m >= 965:
            _pass(now, sync)                          # closing pass, then stop for the day
            return
        if m >= 570:
            _pass(now, sync)
        # sleep until 20 s after the next bar boundary (bars are anchored at 09:30)
        nxt = 570 + ((max(m, 569) - 570) // step + 1) * step
        target = now.normalize() + pd.Timedelta(minutes=min(nxt, 961), seconds=20)
        time.sleep(max(5.0, (target - now_ny()).total_seconds()))


def forever(sync: bool = True) -> None:
    """For a computer that stays on: run each market day's session, sleep in between."""
    while True:
        now = now_ny()
        m = now.hour * 60 + now.minute
        if is_trading_day(now) and 565 <= m < 965:
            if sync:
                git_sync(push=False)
            if strategies():
                loop(sync=sync)
            else:
                print(f"[intraday] {now:%Y-%m-%d %H:%M} no intraday strategies forward testing; checking again in 30 min")
                time.sleep(1800)
                continue
        # sleep until 09:25 New York on the next weekday (holidays are skipped inside the loop)
        day = now.normalize() + pd.Timedelta(days=0 if m < 565 else 1)
        while day.weekday() >= 5:
            day += pd.Timedelta(days=1)
        wake = day + pd.Timedelta(minutes=565)
        print(f"[intraday] sleeping until {wake} New York")
        time.sleep(max(60.0, min((wake - now_ny()).total_seconds(), 6 * 3600)))
