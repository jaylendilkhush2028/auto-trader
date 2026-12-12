"""Backlog idea #216006 (drawdown_control). Generated from research/backlog.jsonl.

drawdown_control | sprint 18 (tactical_allocation) variation: add overlay vol_target; max_dd 0.06 -> 0.03.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216006
    family = "drawdown_control"
    description = "drawdown_control | sprint 18 (tactical_allocation) variation: add overlay vol_target; max_dd 0.06 -> 0.03."
    source = "Sprint 18 variation of tested idea lap_3ac62e9c2f64_drawdown_control (rule: drawdown_control)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'max_dd': 0.03, 'reentry': 20}
    overlays = ['vol_target']
