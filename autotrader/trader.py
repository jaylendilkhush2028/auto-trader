"""Daily trading run: update sleeve ledgers, combine targets, apply risk, send paper orders."""
from __future__ import annotations

import math
from datetime import datetime
from zoneinfo import ZoneInfo

from . import ledger, risk, state
from .combiner import allocate
from .config import has_alpaca_keys, settings
from .data import latest_bars_alpaca
from .intraday import is_intraday
from .regime import current as current_regime
from .strategy import MarketData, discover


def ny_today() -> str:
    return datetime.now(ZoneInfo("America/New_York")).date().isoformat()


def run(dry_run: bool = False, force: bool = False) -> dict:
    """Runs in the last hour before the close. trade.yml fires several times there (GitHub cron can be late
    or skipped); the first run that gets through trades and records `traded_day`, later ones that day skip.
    With keys, a run that isn't within 45 min of the close just refreshes the snapshot."""
    cfg = settings()
    log = {"at": state.now(), "orders": [], "notes": [], "dry_run": dry_run}
    prev = state.read("account.json").get("last_run") or {}
    if not force and not dry_run and prev.get("traded_day") == ny_today():
        log["notes"].append(f"skipped: already traded today ({prev['traded_day']})")
        return log
    if has_alpaca_keys() and not force:
        from .broker import Broker
        b = Broker()
        mins = b.minutes_to_close()
        if mins is None or mins > 45:
            log["notes"].append(f"skipped: market {'closed' if mins is None else f'closes in {mins:.0f} min'}")
            _snapshot(b, b.account() | {"simulated": False}, state.read("account.json").get("regime", {}), log)
            return log
    # intraday strategies trade through `python -m autotrader intraday` (autotrader/intraday_live.py)
    fwd = [s for st, s in discover("forward_test") if not is_intraday(s)]
    appr = [s for st, s in discover("approved") if not is_intraday(s)]
    strategies = fwd + appr
    syms = sorted(set(cfg["universe"]["symbols"]) | {cfg["universe"]["benchmark"]}
                  | {x for s in strategies for x in s.symbols})
    bars = latest_bars_alpaca(syms)
    data = MarketData.from_bars(bars)
    prices = {s: float(data.close[s].dropna().iloc[-1]) for s in data.close.columns if data.close[s].notna().any()}
    day = str(data.close.index[-1].date())
    reg = current_regime(data.close[cfg["universe"]["benchmark"]])

    # --- broker / account -------------------------------------------------
    broker = None
    acct = {"equity": cfg["account"]["starting_capital"], "last_equity": cfg["account"]["starting_capital"],
            "paper": True, "simulated": True}
    if has_alpaca_keys():
        from .broker import Broker
        broker = Broker()
        acct = broker.account() | {"simulated": False}
    equity = acct["equity"]

    # --- kill switch + daily loss limit ----------------------------------
    ok, chg = risk.check_daily_loss(acct["equity"], acct.get("last_equity"))
    if not ok:
        risk.trip(f"daily loss limit hit: {chg:.2%}")
        log["notes"].append(f"DAILY LOSS LIMIT HIT ({chg:.2%}) - kill switch tripped")
    ks = risk.kill_status()
    if ks["killed"]:
        log["notes"].append(f"KILLED: {ks['reason']}")
        if broker and not dry_run:
            broker.cancel_all()
            if cfg["risk"]["flatten_on_kill"]:
                broker.flatten()
                log["notes"].append("flattened all positions")
        if not dry_run:
            log["traded_day"] = ny_today()
        _snapshot(broker, acct, reg, log)
        return log

    # --- per-strategy targets + virtual ledgers ---------------------------
    # This job is the only writer of state/ledger.json (the pipeline only reads it), so it also tidies up:
    # accounts of strategies that left forward_test/approved are closed, and purpose follows the stage.
    led = ledger.load()
    stage_of = {s.name: "forward_test" for s in fwd} | {s.name: "approved" for s in appr}
    for gone in [n for n in led["sleeves"] if n not in stage_of]:
        led["sleeves"].pop(gone)
        log["notes"].append(f"closed virtual account of {gone} (no longer forward testing or approved)")
    for n in [n for n, sl in led["sleeves"].items()
              if stage_of[n] == "forward_test" and ledger.before_restart(sl.get("opened"))]:
        led["sleeves"].pop(n)  # reopened below with fresh capital (forward_test.restart_on)
        log["notes"].append(f"restarted virtual account of {n} after the pause")
    for n, sl in led["sleeves"].items():
        sl["purpose"] = stage_of[n]
    fcfg = cfg["forward_test"]
    real_fwd = fcfg.get("real_orders", False)          # False: forward tests are virtual-only
    sleeve_pct = fcfg["sleeve_pct"] if real_fwd else 0.0
    nominal = fcfg.get("virtual_capital", cfg["account"]["starting_capital"])
    targets = {}
    for s in strategies:
        try:
            sub = data.subset(s.symbols) if s.symbols else data.subset(cfg["universe"]["symbols"])
            w = s.target(sub).iloc[-1]
            targets[s.name] = {k: float(v) for k, v in w.items() if abs(v) > 1e-6}
        except Exception as exc:
            log["notes"].append(f"{s.name}: signal error {exc}")
            targets[s.name] = {}
        if s.name not in led["sleeves"]:
            ledger.open_sleeve(led, s.name, nominal, stage_of[s.name])
        ledger.rebalance(led["sleeves"][s.name], targets[s.name], prices, day)
    ledger.save(led)

    # --- combine into one account-level dollar target ---------------------
    pipe = state.read("pipeline.json", {"strategies": {}})
    dollars: dict[str, float] = {}
    for s in (fwd if real_fwd else []):
        for sym, w in targets[s.name].items():
            dollars[sym] = dollars.get(sym, 0.0) + w * equity * sleeve_pct
    approved_info = {s.name: {"regime_perf": pipe["strategies"].get(s.name, {}).get("regime_perf", {})} for s in appr}
    live = {s.name: ledger.stats(led["sleeves"][s.name]) for s in appr}
    alloc = allocate(approved_info, reg["regime"], live) if appr else {"weights": {}, "benched": {}, "notes": ["no approved strategies yet"]}
    combo_capital = equity * max(0.0, 1 - sleeve_pct * len(fwd))
    for name, aw in alloc["weights"].items():
        for sym, w in targets.get(name, {}).items():
            dollars[sym] = dollars.get(sym, 0.0) + w * aw * combo_capital
    dollars, cap_notes = risk.apply_caps(dollars, equity)
    log["notes"] += cap_notes
    log["allocation"] = alloc
    log["targets"] = {k: round(v, 2) for k, v in dollars.items()}

    # --- orders -----------------------------------------------------------
    if broker:
        pos = broker.positions()
        if not dry_run:
            broker.cancel_all()
        orders = []
        for sym in set(dollars) | set(pos):
            px = prices.get(sym) or pos.get(sym, {}).get("price")
            if not px:
                continue
            tgt = dollars.get(sym, 0.0) / px
            cur = pos.get(sym, {}).get("qty", 0.0)
            diff = math.trunc(tgt - cur)
            if diff == 0 or abs(diff * px) < 50:
                continue
            orders.append((sym, diff))
        for sym, q in sorted(orders, key=lambda x: x[1]):  # sells first
            if dry_run:
                log["orders"].append({"symbol": sym, "qty": q, "status": "dry_run"})
                continue
            try:
                log["orders"].append(broker.submit(sym, q))
            except Exception as exc:
                log["orders"].append({"symbol": sym, "qty": q, "status": f"error: {exc}"})
    else:
        log["notes"].append("no Alpaca keys: virtual accounts only (no broker orders)")
    log["virtual_accounts"] = {s.name: round(ledger.stats(led["sleeves"][s.name]).get("equity", nominal), 2)
                               for s in strategies if s.name in led["sleeves"]}
    if not dry_run:
        log["traded_day"] = ny_today()
    _snapshot(broker, acct, reg, log)
    return log


def refresh() -> dict:
    """Re-read the paper account and positions for the dashboard. Never places orders."""
    prev = state.read("account.json")
    if not has_alpaca_keys():
        return {"notes": ["no Alpaca keys: nothing to refresh"]}
    from .broker import Broker
    b = Broker()
    _snapshot(b, b.account() | {"simulated": False}, prev.get("regime", {}), prev.get("last_run", {}))
    return {"refreshed": state.now()}


def _snapshot(broker, acct, reg, log) -> None:
    snap = {"at": state.now(), "account": acct, "regime": reg, "last_run": log,
            "kill": risk.kill_status()}
    if broker:
        try:
            snap["positions"] = broker.positions()
            snap["orders"] = broker.recent_orders(30)
        except Exception as exc:
            snap["error"] = str(exc)
    hist = state.read("equity_history.json", [])
    if not acct.get("simulated"):
        day = state.now()[:10]
        hist = [h for h in hist if h["date"] != day] + [{"date": day, "equity": acct["equity"]}]
        state.write("equity_history.json", hist[-1000:])
    state.write("account.json", snap)
