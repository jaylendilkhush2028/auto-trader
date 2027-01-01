"""Backlog idea #373020 (drawdown_control). Generated from research/backlog.jsonl.

drawdown_control | slight adjustment: reentry 50 -> 62.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373020
    family = "drawdown_control"
    description = "drawdown_control | slight adjustment: reentry 50 -> 62."
    source = "Sprint 21 variation of tested idea lap_db11b7f5950b_drawdown_control (rule: drawdown_control)"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'max_dd': 0.15, 'reentry': 62, 'n': 202}
    overlays = ['atr_filter', 'market_trend']
