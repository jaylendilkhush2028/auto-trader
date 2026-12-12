"""Backlog idea #216029 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> XLK; n 40 -> 60.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216029
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> XLK; n 40 -> 60."
    source = "Sprint 18 variation of tested idea lap_81e4a6033182_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "XLK"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 120, 'n': 60, 'risk_on': ['XLK'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
