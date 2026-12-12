"""Backlog idea #216215 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 80; SPY -> XLK; n 80 -> 56.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216215
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 80; SPY -> XLK; n 80 -> 56."
    source = "Sprint 18 variation of tested idea lap_0edbdb8d8ff7_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "XLK"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 56, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 151}
    overlays = []
