"""Backlog idea #216329 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 70; trend 70 -> 35; XLK -> XLY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216329
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 70; trend 70 -> 35; XLK -> XLY."
    source = "Sprint 18 variation of tested idea lap_6cb5fe9b4b41_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "XLY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 35, 'n': 30, 'risk_on': ['XLY'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
