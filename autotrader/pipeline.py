"""The strategy pipeline.

candidates/ --(backtest + Monte Carlo + black-day)--> forward_test/ --(3 weeks paper)--> approved/
any failure ------------------------------------------------------------------------> rejected/
"""
from __future__ import annotations

from datetime import date, timedelta

import numpy as np
import pandas as pd

from . import archive, autogen, retest, ideaspace, storage, backlog, backtest, evolve, blackday, intraday, ledger, montecarlo, multiple_testing, network, state
from .config import settings
from .data import load_bars
from .metrics import equity_curve
from .regime import classify, performance_by_regime
from .rundown import write_rundown
from .strategy import MarketData, discover, move

FILE = "pipeline.json"


def _record(pipe: dict, name: str) -> dict:
    return pipe["strategies"].setdefault(name, {"history": []})


def _event(rec: dict, text: str) -> None:
    rec["history"].append({"at": state.now(), "event": text})


def load_market() -> MarketData:
    cfg = settings()
    syms = set(cfg["universe"]["symbols"]) | {cfg["universe"]["benchmark"]}
    for _, s in discover():
        if not intraday.is_intraday(s):
            syms |= set(s.symbols)
    return MarketData.from_bars(load_bars(sorted(syms)))


def test_strategy(strategy, data: MarketData, regimes: pd.Series, save: bool = True, keep: dict | None = None) -> dict:
    """Run backtest -> Monte Carlo -> black-day. Returns summary dict (and, with save, writes full results)."""
    cfg = settings()
    if not strategy.symbols:
        data = data.subset(cfg["universe"]["symbols"])
    # intraday strategies get their own bars and engine; results come back as daily returns, so every
    # test and threshold below is the same for daily and intraday strategies
    res = intraday.run(strategy) if intraday.is_intraday(strategy) else backtest.run(strategy, data)
    bt_ok, bt_reasons = backtest.evaluate(res)
    bench = data.close.get(cfg["universe"]["benchmark"])
    mk = backtest.market_check(res.returns, bench, cfg["universe"]["benchmark"])
    mk_reasons = backtest.market_reasons(mk)
    # the beat-the-market rule is part of the backtest test (Jaylen's standing rule, 2026-12-08)
    bt_ok, bt_reasons = bt_ok and not mk_reasons, bt_reasons + mk_reasons
    mc = montecarlo.run(res.returns, res.trades)
    bd = blackday.run(res.returns, res.weights)
    regime_perf = performance_by_regime(res.returns, regimes)

    eq = equity_curve(res.returns, cfg["account"]["starting_capital"])
    step = max(1, len(eq) // 400)
    bench_eq = None
    if bench is not None:
        b = bench.reindex(eq.index).ffill()
        bench_eq = (b / b.iloc[0] * cfg["account"]["starting_capital"]).iloc[::step].round(2).tolist()
    dd = (eq / eq.cummax() - 1)
    yearly = res.returns.groupby(res.returns.index.year).apply(lambda r: float((1 + r).prod() - 1))
    passed = bt_ok and mc.get("passed") and bd["passed"]
    # thousands of rejects: keep their saved results small (the network map needs ~400-point curves only
    # for strategies good enough to be blended, Sharpe >= network.min_sharpe)
    small = not passed and res.stats.get("sharpe", 0) < cfg.get("network", {}).get("min_sharpe", 0.6)
    if small:
        step *= 4
    if bench_eq is not None and small:
        bench_eq = bench_eq[::4]
    full = {
        "name": strategy.name, "meta": strategy.meta(), "tested_at": state.now(),
        "stats": res.stats, "market": mk,
        "equity": {"dates": [str(d.date()) for d in eq.index[::step]],
                   "values": eq.iloc[::step].round(2).tolist(), "benchmark": bench_eq,
                   "drawdown": dd.iloc[::step].round(4).tolist()},
        "yearly": {int(k): v for k, v in yearly.items()},
        "trades_recent": res.trades.tail(10 if not passed else 50).assign(entry=lambda d: d.entry.astype(str), exit=lambda d: d.exit.astype(str)).to_dict("records"),
        "monte_carlo": mc,  # always keep the fan: the dashboard draws it for every strategy
        "black_day": bd, "regime_perf": regime_perf,
    }
    if save:
        state.write_result(strategy.name, full)
    if keep is not None:   # replay.py: the full results without saving them as a live result file
        keep.update(full)
    reasons = ([f"Backtest: {r}" for r in bt_reasons] + [f"Monte Carlo: {r}" for r in mc.get("reasons", [])]
               + [f"Black day: {r}" for r in bd["reasons"]])
    mc_small = {k: v for k, v in mc.items() if k != "fan"}
    return {"passed": bool(passed), "reasons": reasons,
            "tests": {"backtest": bt_ok, "monte_carlo": bool(mc.get("passed")), "black_day": bd["passed"],
                      "market": not mk_reasons},
            "backtest": res.stats, "market": mk, "monte_carlo": mc_small,
            "black_day": {"passed": bd["passed"], "events_covered": bd["events_covered"]},
            "regime_perf": regime_perf}


def run(retest_all: bool = False) -> dict:
    import time
    t0 = time.time()
    cfg = settings()
    pipe = state.read(FILE, {"strategies": {}})
    from . import laptop
    from_laptop = laptop.absorb(pipe)  # results pushed by the MacBook tester (state/laptop/)
    retested = retest.run(pipe)  # ideas whose old numbers came from a since-fixed bug go back to the queue
    queued = backlog.fill()  # top up candidates/ with the next untested backlog ideas
    data = load_market()
    regimes = classify(data.close[cfg["universe"]["benchmark"]])
    summary = {"queued": queued, "tested": [], "promoted": [], "rejected": [], "approved": [], "rundowns": [],
               "laptop_tested": from_laptop["tested"], "laptop_passes_to_retest": from_laptop["to_retest"],
               **({"retested_after_fix": retested} if retested else {})}

    # 1) candidates -> tests -> forward_test / rejected
    fwd = discover("forward_test")
    # one forward-test slot per idea: send near-clones that haven't traded yet back to the waiting list
    led0 = ledger.load()
    by_key: dict[str, list] = {}
    for _, s in fwd:
        by_key.setdefault(backlog.idea_key(s), []).append(s)
    for key, group in by_key.items():
        if len(group) < 2:
            continue
        group.sort(key=lambda s: (pipe["strategies"].get(s.name, {}).get("dsr") or 0), reverse=True)
        for s in group[1:]:
            if s.name in led0["sleeves"] and led0["sleeves"][s.name].get("history"):
                continue  # already trading: let it finish
            move(s.name, "candidates")
            rec = _record(pipe, s.name)
            rec.pop("forward", None)
            rec["stage"], rec["status"] = "candidates", "passed tests, waiting (a similar strategy is forward testing)"
            _event(rec, f"moved back to waiting: {group[0].name} already forward-tests the same idea ({key})")
            led0["sleeves"].pop(s.name, None)
    # (no ledger.save: trade.yml is the only writer of ledger.json and closes accounts that left)
    fwd = discover("forward_test")
    fwd_count = len(fwd)
    fwd_keys = {backlog.idea_key(s) for _, s in fwd}
    found = discover()
    todo = [s for st, s in found if st == "candidates" or (retest_all and st != "candidates")]
    budget = cfg.get("research_queue", {}).get("test_minutes", 0)
    results = _test_many(todo, data, regimes,  # all CPU cores (Jaylen, 2026-12-09: "get chugging")
                         deadline=(t0 + budget * 60) if budget else None)
    for stage, strat in found:
        rec = _record(pipe, strat.name)
        rec["meta"] = strat.meta()
        if (stage == "candidates" or (retest_all and stage != "candidates")) and strat.name not in results:
            continue  # not reached before the time budget: stays where it is, tested next run
        if stage == "candidates" or (retest_all and stage != "candidates"):
            out = results[strat.name]
            rec.update({k: v for k, v in out.items() if k != "passed"})
            rec["tested_at"] = state.now()
            summary["tested"].append(strat.name)
            if stage != "candidates":
                continue  # retest only refreshes numbers for later stages
            if out["passed"]:
                if backlog.idea_key(strat) in fwd_keys:
                    rec["stage"] = "candidates"
                    rec["status"] = "passed tests, waiting (a similar strategy is forward testing)"
                    continue
                if fwd_count >= cfg["forward_test"]["max_concurrent"]:
                    rec["stage"] = "candidates"
                    rec["status"] = "passed tests, waiting for a forward-test slot"
                    continue
                move(strat.name, "forward_test")
                fwd_count += 1
                fwd_keys.add(backlog.idea_key(strat))
                today = date.today()
                rec["forward"] = {"start": today.isoformat(),
                                  "review": (today + timedelta(days=cfg["forward_test"].get("review_days", 21))).isoformat(),
                                  "end": (today + timedelta(days=cfg["forward_test"]["duration_days"])).isoformat()}
                rec["stage"], rec["status"] = "forward_test", "forward testing on paper"
                _event(rec, "passed backtest, Monte Carlo and black-day tests; started forward test "
                            "(3-day check, 3-week review, 2-month final)")
                summary["promoted"].append(strat.name)
            elif intraday.is_intraday(strat) and _short_intraday_history(out):
                # too little intraday history to judge (Yahoo keeps ~2 years of hourly, 60 days of minute
                # bars), and not losing money: wait in candidates until Alpaca keys bring the full history
                rec["stage"] = "candidates"
                rec["status"] = "waiting for more intraday history (Alpaca keys give data back to 2016)"
            else:
                move(strat.name, "rejected")
                rec["stage"], rec["status"] = "rejected", "failed pre-forward tests"
                _event(rec, "rejected: " + "; ".join(out["reasons"])[:500])
                _slim(rec)
                summary["rejected"].append(strat.name)
        else:
            rec["stage"] = stage

    # 1a) results saved between 2026-12-09 01:45 and 02:30 UTC dropped the Monte Carlo chart of rejects;
    #     re-run a few hundred of them per run so every strategy page shows its chart again (verdicts unchanged)
    summary["fan_backfill"] = _backfill_fans(pipe, data, regimes, found)

    # 1b) standing rule (Jaylen, 2026-12-08): everything already on paper or approved must also beat the
    #     market over its backtest; any that don't are pulled out
    summary["pulled_market"] = recheck_market(pipe, data)

    # 2) forward testing with checkpoints (Jaylen, 2026-12-07):
    #    3 trading days: check the rules, mark a failure but keep running
    #    3 weeks:        failure -> pulled out (rejected, rundown); pass -> rundown and keep running
    #    2 months:       final verdict -> approved / rejected (rundown)
    fcfg = cfg["forward_test"]
    early_days = fcfg.get("early_check_days", 3)
    review_days = fcfg.get("review_days", 21)
    summary.setdefault("checkpoints", [])
    led = ledger.load()
    iled = ledger.load(ledger.INTRADAY_FILE)  # intraday accounts (written by the intraday runner only)
    for _, strat in discover("forward_test"):
        rec = _record(pipe, strat.name)
        fw = rec.setdefault("forward", {"start": date.today().isoformat()})
        fw = _restart_after_pause(rec)
        start = date.fromisoformat(fw["start"])
        fw["review"] = fw.get("review") or (start + timedelta(days=review_days)).isoformat()
        fw["end"] = (start + timedelta(days=fcfg["duration_days"])).isoformat()
        cps = fw.setdefault("checkpoints", {})
        sl = led["sleeves"].get(strat.name) or iled["sleeves"].get(strat.name)
        if sl and ledger.before_restart(sl.get("opened")):
            sl = None  # account from before the restart: the trading job replaces it on its next run
        fw["live"] = ledger.stats(sl) if sl else {"days": 0}
        today = date.today().isoformat()

        if "day3" not in cps and fw["live"].get("days", 0) >= early_days:
            ok, reasons = evaluate_forward(rec, fw["live"], min_days=early_days)
            cps["day3"] = {"at": today, "passed": ok, "reasons": reasons}
            if not ok:
                rec["forward_warning"] = True
                _event(rec, "3-day check FAILED (marked, keeps running to the 3-week review): " + "; ".join(reasons))
            else:
                _event(rec, "3-day check passed")
            summary["checkpoints"].append(f"{strat.name}: 3-day {'pass' if ok else 'FAIL'}")

        if "week3" not in cps and today >= fw["review"]:
            ok, reasons = evaluate_forward(rec, fw["live"])
            path = write_rundown(strat.name, rec, ok, reasons, label="3-week review")
            cps["week3"] = {"at": today, "passed": ok, "reasons": reasons,
                            "rundown": str(path.relative_to(path.parents[1]))}
            fw["rundown"] = cps["week3"]["rundown"]
            summary["checkpoints"].append(f"{strat.name}: 3-week {'pass' if ok else 'FAIL'}")
            if not ok:
                summary["rundowns"].append(str(path))
                move(strat.name, "rejected")
                rec["stage"], rec["status"] = "rejected", "failed forward test (3-week review)"
                _event(rec, "pulled out at the 3-week review: " + "; ".join(reasons))
                summary["rejected"].append(strat.name)
                led["sleeves"].pop(strat.name, None)
                continue
            rec["status"] = "forward testing on paper (passed 3-week review, running to 2 months)"
            _event(rec, "passed the 3-week review; keeps forward testing to 2 months")
            summary.setdefault("review_passed", []).append(strat.name)

        if today < fw["end"]:
            continue
        ok, reasons = evaluate_forward(rec, fw["live"])
        path = write_rundown(strat.name, rec, ok, reasons, label="2-month final")
        summary["rundowns"].append(str(path))
        cps["month2"] = {"at": today, "passed": ok, "reasons": reasons}
        fw["rundown"] = str(path.relative_to(path.parents[1]))
        if ok:
            move(strat.name, "approved")
            rec["stage"], rec["status"] = "approved", "approved for the combiner"
            _event(rec, "passed the 2-month forward test; approved")
            summary["approved"].append(strat.name)
            if sl:
                sl["purpose"] = "approved"
        else:
            move(strat.name, "rejected")
            rec["stage"], rec["status"] = "rejected", "failed forward test (2-month final)"
            _event(rec, "rejected after the 2-month forward test: " + "; ".join(reasons))
            summary["rejected"].append(strat.name)
            led["sleeves"].pop(strat.name, None)
    # (no ledger.save: trade.yml is the only writer of ledger.json and closes accounts that left)

    for _, strat in discover("approved"):
        rec = _record(pipe, strat.name)
        rec["stage"] = "approved"
        sl = led["sleeves"].get(strat.name) or iled["sleeves"].get(strat.name)
        if sl:
            rec["live"] = ledger.stats(sl)

    # multiple-testing guard: trial count + deflated Sharpe on every record; flag lucky-looking passes
    mt = multiple_testing.annotate(pipe)
    for name in mt["flagged"]:
        rec = pipe["strategies"][name]
        if not rec.get("luck_flag_noted"):
            _event(rec, f"luck warning: deflated Sharpe {rec['dsr']:.2f} < {mt['threshold']} after {mt['trials']} trials "
                        f"(a Sharpe near {mt['sharpe_needed_to_beat_luck']} is expected from luck alone)")
            rec["luck_flag_noted"] = True
    summary["luck_flags"] = mt["flagged"]
    summary["trials"] = mt["trials"]

    pipe["updated"] = state.now()
    pipe.setdefault("runs", []).append({"at": state.now(), **{k: (len(v) if isinstance(v, list) else v) for k, v in summary.items()}})
    pipe["runs"] = pipe["runs"][-90:]
    state.write(FILE, pipe)
    pipe["backlog"] = backlog.sync(pipe)
    summary["evolved"] = evolve.run(pipe)  # breed children from the best near-misses
    try:  # strategy network: queue blends of good, unrelated strategies + write state/network.json
        summary["network_proposals"] = network.run(pipe)["queued_now"]
    except Exception as exc:  # the map is a helper: never let it stop a pipeline run
        print(f"[network] skipped: {exc}")
        summary["network_proposals"] = []
    try:  # never run dry: generate new variations of tested ideas when the queue gets low
        summary["random_blends"] = autogen.random_blends()
        summary["autogen"] = autogen.refill()
    except Exception as exc:
        print(f"[autogen] skipped: {exc}")
        summary["autogen"] = summary.get("autogen", [])
    try:  # idea space: common ideas, then slight adjustments, never one tested before (Jaylen: "up to a million")
        summary["ideaspace"] = ideaspace.draw()
    except Exception as exc:
        print(f"[ideaspace] skipped: {exc}")
        summary["ideaspace"] = []
    pipe["backlog"] = backlog.sync(pipe)
    pipe["passes"] = backlog.passes(pipe)
    # keep live files small: rejected ideas not worth looking at again go to one compressed file per run
    try:  # storage watch: measure limits, prune old reject details, tight mode at 90% (testing never stops)
        summary["storage"] = storage.run(pipe)
    except Exception as exc:
        print(f"[storage] skipped: {exc}")
        summary["storage"] = {}
    try:  # research/log.jsonl must stay under GitHub's 100 MB file limit or the results push is refused
        rotated = archive.rotate_logs()
        if rotated:
            print(f"[archive] rotated logs: {rotated}")
    except Exception as exc:  # noqa: BLE001
        print(f"[archive] log rotation skipped: {exc}")
    summary["archived"] = archive.run(pipe)
    pipe["backlog"] = backlog.sync(pipe)
    # minutes this run used (the continuous cycle keeps each UTC day inside research_queue.daily_minutes)
    pipe["runs"][-1]["minutes"] = round((time.time() - t0) / 60, 1)
    pipe["runs"][-1]["autogen"] = len(summary["autogen"])
    pipe["runs"][-1]["ideaspace"] = len(summary.get("ideaspace", []))
    pipe["runs"][-1]["random_blends"] = len(summary.get("random_blends", []))
    pipe["runs"][-1]["archived"] = summary["archived"]["archived"]
    pipe["runs"][-1]["storage_pct"] = summary["storage"].get("pct")
    state.write(FILE, pipe)
    return summary


def _backfill_fans(pipe: dict, data: MarketData, regimes: pd.Series, found: list, limit: int = 400) -> int:
    todo = []
    for stage, strat in found:
        if stage != "rejected" or len(todo) >= limit:
            continue
        mc = state.read_result(strat.name).get("monte_carlo") or {}
        if mc and "fan" not in mc:
            todo.append(strat)
    if todo:
        _test_many(todo, data, regimes)  # rewrites state/results/<name>.json with the chart
    return len(todo)


_POOL_ARGS: tuple = ()


def _test_one(i: int) -> dict:
    strategies, data, regimes = _POOL_ARGS
    try:
        return test_strategy(strategies[i], data, regimes)
    except Exception as exc:
        return {"passed": False, "reasons": [f"error during testing: {exc}"], "tests": {}}


def _test_indexed(i: int):
    return i, _test_one(i)


def _test_many(strategies: list, data: MarketData, regimes: pd.Series, deadline: float | None = None) -> dict:
    """Test strategies on every CPU core. Forked workers share the market data; each writes its own result
    file and returns the summary. Falls back to one process where fork isn't available.

    With a `deadline` (time.time() value), testing stops once it passes: strategies not reached are left out of the
    result and stay in candidates/ for the next run, so a slow batch never hits the job timeout and loses the run.
    They are tested in a shuffled order so the leftovers are a fair slice of the mix."""
    import multiprocessing as mp
    import os
    import random
    import time
    global _POOL_ARGS
    intraday.preload(strategies)   # bars fetched once, serially; forked workers share them read-only
    _POOL_ARGS = (strategies, data, regimes)
    order = list(range(len(strategies)))
    random.Random(len(strategies)).shuffle(order)
    workers = int(os.environ.get("AUTOTRADER_WORKERS", 0)) or os.cpu_count() or 1
    outs: dict[int, dict] = {}
    t_start, step = time.time(), max(1, len(order) // 10)
    if workers > 1 and len(strategies) > 20 and "fork" in mp.get_all_start_methods():
        pool = mp.get_context("fork").Pool(workers)
        try:
            for i, out in pool.imap_unordered(_test_indexed, order, chunksize=4):
                outs[i] = out
                if len(outs) % step == 0:
                    print(f"[pipeline] tested {len(outs)}/{len(order)} in {(time.time() - t_start) / 60:.1f} min", flush=True)
                if deadline and time.time() > deadline:
                    print(f"[pipeline] time budget reached: {len(order) - len(outs)} left for the next run", flush=True)
                    break
        finally:
            pool.terminate()
            pool.join()
    else:
        for i in order:
            outs[i] = _test_one(i)
            if deadline and time.time() > deadline:
                print(f"[pipeline] time budget reached: {len(order) - len(outs)} left for the next run", flush=True)
                break
    _POOL_ARGS = ()
    return {strategies[i].name: o for i, o in outs.items()}


def _slim(rec: dict) -> None:
    """Rejected records only need summary numbers (pipeline.json holds thousands of them)."""
    rec.pop("regime_perf", None)
    mc = rec.get("monte_carlo") or {}
    rec["monte_carlo"] = {k: mc[k] for k in ("profitable_pct", "within_dd_pct", "passed") if k in mc}
    rec["reasons"] = (rec.get("reasons") or [])[:6]
    rec["history"] = (rec.get("history") or [])[-4:]


def recheck_market(pipe: dict, data: MarketData) -> list[str]:
    """Apply the beat-the-market rule to strategies already forward testing or approved."""
    cfg = settings()
    if not cfg["backtest"]["pass"].get("must_beat_benchmark", True):
        return []
    bsym = cfg["universe"]["benchmark"]
    pulled = []
    led = ledger.load()
    for stage in ("forward_test", "approved"):
        for _, strat in discover(stage):
            rec = _record(pipe, strat.name)
            try:
                d = data if strat.symbols else data.subset(cfg["universe"]["symbols"])
                res = intraday.run(strat) if intraday.is_intraday(strat) else backtest.run(strat, d)
            except Exception as exc:  # can't check now: leave it running, try again next run
                print(f"[market check] {strat.name}: {exc}")
                continue
            mk = backtest.market_check(res.returns, data.close.get(bsym), bsym)
            rec["market"] = mk
            rec.setdefault("tests", {})["market"] = not backtest.market_reasons(mk)
            why = backtest.market_reasons(mk)
            if not why:
                continue
            move(strat.name, "rejected")
            rec["stage"] = "rejected"
            rec["status"] = f"pulled: does not beat the market ({stage.replace('_', ' ')})"
            rec["tests"]["backtest"] = False
            rec["reasons"] = [f"Backtest: {r}" for r in why] + [r for r in rec.get("reasons", []) if not r.startswith("Backtest:")]
            _event(rec, f"pulled out of {stage.replace('_', ' ')} by the beat-the-market rule: " + "; ".join(why))
            led["sleeves"].pop(strat.name, None)
            pulled.append(strat.name)
    # (no ledger.save: trade.yml is the only writer of ledger.json and closes accounts that left)
    return pulled


def _short_intraday_history(out: dict) -> bool:
    """Intraday result that can't be judged yet: history below the minimum, no Alpaca keys (so only
    Yahoo's short window), and profitable after costs. Short history also makes the trade-count,
    Monte Carlo and black-day checks fail, so those failures don't count against it here."""
    from .config import has_alpaca_keys
    reasons = out.get("reasons") or []
    short = any("years of history" in r for r in reasons)
    beats = (out.get("market") or {}).get("beats", True)  # over the short window it must still beat SPY
    return short and not has_alpaca_keys() and out.get("backtest", {}).get("total_return", 0) > 0 and beats


def _restart_after_pause(rec: dict) -> dict:
    """Start a forward test over if it began before `forward_test.restart_on` (once: its new start is that date)."""
    fw = rec["forward"]
    if ledger.before_restart(fw["start"]):
        old = fw["start"]
        fw = rec["forward"] = {"start": str(settings()["forward_test"]["restart_on"])}
        rec.pop("forward_warning", None)
        _event(rec, f"forward test started over on {fw['start']} (first start {old}): the bot was switched off in between")
    return fw


def evaluate_forward(rec: dict, live: dict, min_days: int = 5) -> tuple[bool, list[str]]:
    p = settings()["forward_test"]["pass"]
    reasons = []
    if live.get("days", 0) < min_days:
        reasons.append(f"only {live.get('days', 0)} trading days recorded")
    if -live.get("max_drawdown", 0) > p["max_drawdown"]:
        reasons.append(f"forward drawdown {-live['max_drawdown']:.1%} > {p['max_drawdown']:.0%}")
    if -live.get("worst_day", 0) > p["max_daily_loss"]:
        reasons.append(f"worst day {-live['worst_day']:.1%} > {p['max_daily_loss']:.0%}")
    bt = rec.get("backtest", {})
    n = max(live.get("days", 0), 1)
    exp_daily = (1 + bt.get("cagr", 0)) ** (1 / 252) - 1
    sd_daily = bt.get("volatility", 0) / np.sqrt(252)
    expected = (1 + exp_daily) ** n - 1
    floor = expected - p["max_shortfall_sigmas"] * sd_daily * np.sqrt(n)
    rec.setdefault("forward", {})["expected_return"] = expected
    if live.get("return", 0) < floor:
        reasons.append(f"forward return {live.get('return', 0):.2%} far below backtest expectation "
                       f"{expected:.2%} (floor {floor:.2%})")
    return not reasons, reasons
