"""Risk guardrails: kill switch, daily loss limit, position + gross exposure caps."""
from __future__ import annotations

import os

from . import state
from .config import ROOT, settings

KILL_FILE = ROOT / "KILL_SWITCH"


def kill_status() -> dict:
    """Trading halts if ANY of: KILL_SWITCH file exists in the repo, env TRADING_HALTED=1,
    or state/risk.json says killed (set automatically by the daily loss limit)."""
    if KILL_FILE.exists():
        return {"killed": True, "reason": f"KILL_SWITCH file present: {KILL_FILE.read_text().strip() or 'manual'}"}
    if os.environ.get("TRADING_HALTED", "").lower() in ("1", "true", "yes"):
        return {"killed": True, "reason": "TRADING_HALTED environment variable"}
    rs = state.read("risk.json")
    if rs.get("killed"):
        return {"killed": True, "reason": rs.get("reason", "risk state")}
    return {"killed": False, "reason": ""}


def trip(reason: str) -> None:
    state.write("risk.json", {"killed": True, "reason": reason, "at": state.now()})


def reset() -> None:
    state.write("risk.json", {"killed": False, "reason": "", "at": state.now()})
    if KILL_FILE.exists():
        KILL_FILE.unlink()


def check_daily_loss(equity: float, last_equity: float) -> tuple[bool, float]:
    if not last_equity:
        return True, 0.0
    chg = equity / last_equity - 1
    return chg > -settings()["risk"]["daily_loss_limit_pct"], chg


def apply_caps(target_dollars: dict[str, float], equity: float) -> tuple[dict[str, float], list[str]]:
    r = settings()["risk"]
    notes, out = [], {}
    cap = r["max_position_pct"] * equity
    for sym, d in target_dollars.items():
        if abs(d) > cap:
            notes.append(f"{sym}: capped {d:,.0f} -> {cap * (1 if d > 0 else -1):,.0f}")
            d = cap if d > 0 else -cap
        out[sym] = d
    gross = sum(abs(v) for v in out.values())
    max_gross = r["max_gross_exposure"] * equity
    if gross > max_gross > 0:
        scale = max_gross / gross
        notes.append(f"gross {gross:,.0f} scaled by {scale:.2f}")
        out = {k: v * scale for k, v in out.items()}
    return out, notes
