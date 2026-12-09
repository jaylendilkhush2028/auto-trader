"""Backlog idea #3119 (pullback_in_trend). Generated from research/backlog.jsonl.

Buy a 3% pullback of QQQ from its 10-day high, sell at a new high
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3119
    family = "pullback_in_trend"
    description = "Buy a 3% pullback of QQQ from its 10-day high, sell at a new high"
    source = "Connors & Alvarez (2008): buy pullbacks above the 200-day"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'n': 10, 'drop': 0.03, 'trend': 200}
    overlays = []
