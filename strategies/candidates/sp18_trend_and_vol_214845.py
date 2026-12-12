"""Backlog idea #216424 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 50 -> 62; n 62 -> 93; n 93 -> 46.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216424
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 50 -> 62; n 62 -> 93; n 93 -> 46."
    source = "Sprint 18 variation of tested idea lap_0d73e4378a23_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 46, 'risk_on': ['XLK'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
