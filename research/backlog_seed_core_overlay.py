"""Core + intraday overlay ideas (2026-12-09): `core_overlay` rule in autotrader/intraday_rules.py.

Flat-at-the-close intraday rules can't beat SPY buy-and-hold after costs, so each idea here holds a core position
overnight (with or without a 200-day trend filter) and uses one published intraday rule to add exposure during the day.
Appends only never-seen names/signatures to research/backlog.jsonl.

    python research/backlog_seed_core_overlay.py
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from autotrader import backlog  # noqa: E402
from autotrader.evolve import signature  # noqa: E402
from autotrader.intraday_rules import INFO  # noqa: E402
from autotrader.universes import LEVERAGE  # noqa: E402

STEP = {"5m": 5, "15m": 15, "30m": 30, "1h": 60}


def signal_params(sig: str, tf: str) -> dict:
    m = STEP[tf]
    if sig == "momentum_last":
        k = max(30, m)
        return {"first_minutes": k, "hold_minutes": k}
    if sig == "orb":
        return {"range_minutes": m if m >= 5 else 5}
    return {}


def ideas() -> list[dict]:
    desc, src, url = INFO["core_overlay"]
    out = []
    for sig in ("noise_area", "vwap_trend", "momentum_last", "orb"):
        for sym in ("SPY", "QQQ", "SSO", "QLD"):
            for tf in ("5m", "15m", "30m", "1h"):
                for core in (0.6, 0.8):
                    for trend in (0, 200):
                        p = {"signal": sig, "signal_params": signal_params(sig, tf), "core": core,
                             "tilt": round(1 - core, 2), "trend_days": trend, "long_only": True}
                        name = (f"co_{sig}_{sym.lower()}_{tf}_c{int(core * 100)}" + (f"_t{trend}" if trend else "")).lower()
                        e = {"name": name, "family": "intraday_core_overlay", "core_idea": "intraday_core_overlay",
                             "rule": "core_overlay", "symbols": [sym], "timeframe": tf, "flat_overnight": False,
                             "params": p, "overlays": [], "priority": 1, "origin": "core_overlay",
                             "summary": f"{desc} Core {core:.0%} of {sym}" + (", 200-day trend filter" if trend else "")
                                        + f", {sig} tilt {1 - core:.0%} on {tf} bars.",
                             "why": "Intraday rules alone miss the overnight and trend return; a held core keeps it.",
                             "source": src, "url": url}
                        if LEVERAGE.get(sym, 1) > 1:
                            e["leverage"] = LEVERAGE[sym]
                        out.append(e)
    # round 2 (2026-12-09 verdicts): QLD cores beat SPY 7-11x but drew down 30-39%; QQQ cores kept DD at 15-18% but
    # trailed SPY. Smaller leveraged cores with a separate tilt size, trend filter on, best two signals.
    for sig in ("noise_area", "orb"):
        for sym in ("QLD", "SSO", "QQQ"):
            for tf in ("30m", "1h"):
                for core in (0.3, 0.4, 0.5):
                    for tilt in (0.3, 0.5):
                        p = {"signal": sig, "signal_params": signal_params(sig, tf), "core": core, "tilt": tilt,
                             "trend_days": 200, "long_only": True}
                        name = f"co2_{sig}_{sym.lower()}_{tf}_c{int(core * 100)}_k{int(tilt * 100)}_t200"
                        e = {"name": name, "family": "intraday_core_overlay", "core_idea": "intraday_core_overlay",
                             "rule": "core_overlay", "symbols": [sym], "timeframe": tf, "flat_overnight": False,
                             "params": p, "overlays": [], "priority": 1, "origin": "core_overlay",
                             "summary": f"{desc} Core {core:.0%} of {sym} with a 200-day trend filter, {sig} tilt "
                                        f"{tilt:.0%} on {tf} bars.",
                             "why": "Smaller leveraged core: keep the excess return, bring drawdown under 20%.",
                             "source": src, "url": url}
                        if LEVERAGE.get(sym, 1) > 1:
                            e["leverage"] = LEVERAGE[sym]
                        out.append(e)
    return out


def main() -> list[dict]:
    entries = backlog.load()
    sigs, names, top = backlog.taken()
    sigs |= {signature(e) for e in entries}
    names |= {e["name"] for e in entries}
    next_id = max([top] + [e.get("id", 0) for e in entries]) + 1
    added = []
    for e in ideas():
        s = signature(e)
        if e["name"] in names or s in sigs:
            continue
        names.add(e["name"]); sigs.add(s)
        added.append({"id": next_id, "added": date.today().isoformat(), **e, "status": "queued"})
        next_id += 1
    if added:
        with backlog.FILE.open("a") as fh:
            for e in added:
                fh.write(json.dumps(e) + "\n")
    print(f"added {len(added)} core + overlay ideas")
    return added


if __name__ == "__main__":
    main()
