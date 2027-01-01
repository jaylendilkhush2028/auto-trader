"""Backlog idea #372876 (drawdown_control). Generated from research/backlog.jsonl.

drawdown_control | slight adjustment: max_dd 0.3 -> 0.48.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372876
    family = "drawdown_control"
    description = "drawdown_control | slight adjustment: max_dd 0.3 -> 0.48."
    source = "Sprint 6 variation of tested idea lap_c6caafdae236_drawdown_control (rule: drawdown_control)"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'max_dd': 0.48, 'reentry': 20}
    overlays = ['atr_size', 'market_trend']
