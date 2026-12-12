"""Backlog idea #216012 (drawdown_control). Generated from research/backlog.jsonl.

drawdown_control | sprint 18 (tactical_allocation) variation: add overlay crash_vol; max_dd 0.06 -> 0.075.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216012
    family = "drawdown_control"
    description = "drawdown_control | sprint 18 (tactical_allocation) variation: add overlay crash_vol; max_dd 0.06 -> 0.075."
    source = "Sprint 18 variation of tested idea lap_3ac62e9c2f64_drawdown_control (rule: drawdown_control)"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'max_dd': 0.075, 'reentry': 20}
    overlays = ['crash_vol']
