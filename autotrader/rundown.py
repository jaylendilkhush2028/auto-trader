"""Forward-test rundown reports (3-week review and 2-month final), markdown in reports/."""
from __future__ import annotations

from datetime import date
from pathlib import Path

from .config import REPORTS_DIR


def _pct(x):
    return "n/a" if x is None else f"{x:.2%}"


def write_rundown(name: str, rec: dict, passed: bool, reasons: list[str], label: str = "final") -> Path:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    fw, live, bt = rec.get("forward", {}), rec.get("forward", {}).get("live", {}), rec.get("backtest", {})
    mc = rec.get("monte_carlo", {})
    lines = [
        f"# Forward-test rundown ({label}): {name}",
        "",
        f"**Verdict: {('APPROVED' if 'final' in label else 'PASSED, keeps running') if passed else ('PULLED OUT' if 'final' not in label else 'REJECTED')}**  ",
        f"Period: {fw.get('start')} to {fw.get('end')} ({live.get('days', 0)} trading days)",
        "",
        f"**Idea:** {rec.get('meta', {}).get('description', '')}  ",
        f"**Source:** {rec.get('meta', {}).get('source', '')}",
        "",
        "## Live paper results vs backtest",
        "",
        "| Metric | Forward test | Backtest |",
        "|---|---|---|",
        f"| Return | {_pct(live.get('return'))} | expected {_pct(fw.get('expected_return'))} over same days |",
        f"| Sharpe (ann.) | {live.get('sharpe', 0):.2f} | {bt.get('sharpe', 0):.2f} |",
        f"| Max drawdown | {_pct(live.get('max_drawdown'))} | {_pct(bt.get('max_drawdown'))} |",
        f"| Worst day | {_pct(live.get('worst_day'))} | {_pct(bt.get('worst_day'))} |",
        f"| Winning days | {_pct(live.get('win_days'))} | trade win rate {_pct(bt.get('win_rate'))} |",
        "",
        "## Pre-forward tests",
        "",
        f"- Backtest: {bt.get('years')} yrs, CAGR {_pct(bt.get('cagr'))}, {bt.get('trades')} trades",
        f"- Monte Carlo: {_pct(mc.get('profitable_pct'))} of runs profitable, 95th-pct drawdown {_pct(mc.get('dd_p95'))}",
        f"- Multiple testing: deflated Sharpe {rec.get('dsr', 'n/a')} after {rec.get('trials_at_test', 'n/a')} strategies tried"
        + (" (LUCK WARNING: below 0.95, this pass may be chance)" if rec.get("luck_flag") else ""),
        "",
        "## Why" if reasons else "## Notes",
        "",
    ]
    lines += [f"- {r}" for r in reasons] or ["- Met every forward-test rule."]
    tag = label.split()[0].replace("-", "")
    p = REPORTS_DIR / f"{date.today().isoformat()}_{name}_{tag}_rundown.md"
    p.write_text("\n".join(lines) + "\n")
    return p
