"""Backlog idea #216102 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 126; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216102
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 126; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_babf06b55339_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 20, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 126}
    overlays = ['atr_size', 'market_trend']
