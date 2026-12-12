"""Backlog idea #216084 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 30 -> 45; long_n 252 -> 378; long_n 378 -> 472.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216084
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 30 -> 45; long_n 252 -> 378; long_n 378 -> 472."
    source = "Sprint 18 variation of tested idea lap_8ca4f3008f85_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 45, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 472}
    overlays = ['crash_vol']
