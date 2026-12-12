"""Backlog idea #216491 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 50 -> 100; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216491
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 50 -> 100; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_0d73e4378a23_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 100, 'risk_on': ['XLK'], 'risk_off': ['GLD']}
    overlays = ['atr_size', 'market_trend']
