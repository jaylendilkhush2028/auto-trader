"""Backlog idea #216478 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> XLY; trend 200 -> 100.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216478
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> XLY; trend 200 -> 100."
    source = "Sprint 18 variation of tested idea lap_61632fa88a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "XLY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['XLY'], 'risk_off': ['GLD']}
    overlays = ['atr_filter']
