"""Backlog idea #216435 (drawdown_control). Generated from research/backlog.jsonl.

drawdown_control | sprint 18 (tactical_allocation) variation: reentry 50 -> 35; QQQ -> XLY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216435
    family = "drawdown_control"
    description = "drawdown_control | sprint 18 (tactical_allocation) variation: reentry 50 -> 35; QQQ -> XLY."
    source = "Sprint 18 variation of tested idea lap_db11b7f5950b_drawdown_control (rule: drawdown_control)"
    symbols = ["XLY"]
    trade_symbols = []
    params = {'max_dd': 0.15, 'reentry': 35, 'n': 202}
    overlays = ['atr_filter']
