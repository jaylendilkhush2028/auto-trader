"""Backlog idea #216092 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay crash_vol; XLK -> TQQQ; trend 100 -> 200.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216092
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay crash_vol; XLK -> TQQQ; trend 100 -> 200."
    source = "Sprint 18 variation of tested idea lap_0d73e4378a23_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['atr_size', 'crash_vol']
