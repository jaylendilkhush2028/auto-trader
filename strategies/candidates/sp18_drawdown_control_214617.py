"""Backlog idea #216196 (drawdown_control). Generated from research/backlog.jsonl.

drawdown_control | sprint 18 (tactical_allocation) variation: QQQ -> TQQQ; n 202 -> 101.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216196
    family = "drawdown_control"
    description = "drawdown_control | sprint 18 (tactical_allocation) variation: QQQ -> TQQQ; n 202 -> 101."
    source = "Sprint 18 variation of tested idea lap_db11b7f5950b_drawdown_control (rule: drawdown_control)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'max_dd': 0.15, 'reentry': 50, 'n': 101}
    overlays = ['atr_filter']
