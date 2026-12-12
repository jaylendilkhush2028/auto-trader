"""Backlog idea #216333 (drawdown_control). Generated from research/backlog.jsonl.

drawdown_control | sprint 18 (tactical_allocation) variation: add overlay crash_vol; reentry 50 -> 75; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216333
    family = "drawdown_control"
    description = "drawdown_control | sprint 18 (tactical_allocation) variation: add overlay crash_vol; reentry 50 -> 75; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_db11b7f5950b_drawdown_control (rule: drawdown_control)"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'max_dd': 0.15, 'reentry': 75, 'n': 202}
    overlays = ['atr_filter', 'crash_vol', 'market_trend']
