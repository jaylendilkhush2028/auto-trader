"""Backlog idea #216386 (drawdown_control). Generated from research/backlog.jsonl.

drawdown_control | sprint 18 (tactical_allocation) variation: reentry 20 -> 25; reentry 25 -> 31.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216386
    family = "drawdown_control"
    description = "drawdown_control | sprint 18 (tactical_allocation) variation: reentry 20 -> 25; reentry 25 -> 31."
    source = "Sprint 18 variation of tested idea lap_3ac62e9c2f64_drawdown_control (rule: drawdown_control)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'max_dd': 0.06, 'reentry': 31}
    overlays = []
