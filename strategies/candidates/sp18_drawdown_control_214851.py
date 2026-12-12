"""Backlog idea #216430 (drawdown_control). Generated from research/backlog.jsonl.

drawdown_control | sprint 18 (tactical_allocation) variation: reentry 20 -> 14; add overlay vol_target.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216430
    family = "drawdown_control"
    description = "drawdown_control | sprint 18 (tactical_allocation) variation: reentry 20 -> 14; add overlay vol_target."
    source = "Sprint 18 variation of tested idea lap_c6caafdae236_drawdown_control (rule: drawdown_control)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'max_dd': 0.15, 'reentry': 14}
    overlays = ['atr_size', 'vol_target']
