"""Backlog idea #4600 (pullback_in_trend). Generated from research/backlog.jsonl.

Buy a 3% pullback of IWM from its 20-day high, sell at a new high
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4600
    family = "pullback_in_trend"
    description = "Buy a 3% pullback of IWM from its 20-day high, sell at a new high"
    source = "Connors & Alvarez (2008): buy pullbacks above the 200-day"
    symbols = ["IWM"]
    trade_symbols = []
    params = {'n': 20, 'drop': 0.03, 'trend': 200}
    overlays = []
