"""Backlog idea #371233 (drawdown_control). Generated from research/backlog.jsonl.

drawdown_control | slight adjustment: reentry 20 -> 12.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371233
    family = "drawdown_control"
    description = "drawdown_control | slight adjustment: reentry 20 -> 12."
    source = "Sprint 12 variation of tested idea lap_3ac62e9c2f64_drawdown_control (rule: drawdown_control)"
    symbols = ["XLY"]
    trade_symbols = []
    params = {'max_dd': 0.09, 'reentry': 12}
    overlays = []
