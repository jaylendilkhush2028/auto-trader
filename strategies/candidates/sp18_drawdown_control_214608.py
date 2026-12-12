"""Backlog idea #216187 (drawdown_control). Generated from research/backlog.jsonl.

drawdown_control | sprint 18 (tactical_allocation) variation: max_dd 0.15 -> 0.075; add overlay crash_vol.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216187
    family = "drawdown_control"
    description = "drawdown_control | sprint 18 (tactical_allocation) variation: max_dd 0.15 -> 0.075; add overlay crash_vol."
    source = "Sprint 18 variation of tested idea lap_db11b7f5950b_drawdown_control (rule: drawdown_control)"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'max_dd': 0.075, 'reentry': 50, 'n': 202}
    overlays = ['atr_filter', 'crash_vol']
