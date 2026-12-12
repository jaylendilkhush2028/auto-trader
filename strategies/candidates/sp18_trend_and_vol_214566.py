"""Backlog idea #216145 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 50; trend 50 -> 25.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216145
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 50; trend 50 -> 25."
    source = "Sprint 18 variation of tested idea lap_22bf91dc218b_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 25, 'n': 10, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 403}
    overlays = ['atr_size']
