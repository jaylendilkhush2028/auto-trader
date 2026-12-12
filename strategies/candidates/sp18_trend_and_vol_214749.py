"""Backlog idea #216328 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 20; long_n 252 -> 176; QQQ -> SPY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216328
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 20; long_n 252 -> 176; QQQ -> SPY."
    source = "Sprint 18 variation of tested idea lap_81e4a6033182_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 120, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 176}
    overlays = ['atr_size']
