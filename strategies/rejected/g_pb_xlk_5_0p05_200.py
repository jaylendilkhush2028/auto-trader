"""Backlog idea #3625 (pullback_in_trend). Generated from research/backlog.jsonl.

Buy a 5% pullback of XLK from its 5-day high, sell at a new high
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3625
    family = "pullback_in_trend"
    description = "Buy a 5% pullback of XLK from its 5-day high, sell at a new high"
    source = "Connors & Alvarez (2008): buy pullbacks above the 200-day"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'n': 5, 'drop': 0.05, 'trend': 200}
    overlays = []
