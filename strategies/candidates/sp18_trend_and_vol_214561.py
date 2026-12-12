"""Backlog idea #216140 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 50; n 40 -> 50; long_n 252 -> 126.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216140
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 50; n 40 -> 50; long_n 252 -> 126."
    source = "Sprint 18 variation of tested idea lap_9ab5d539a0f3_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 50, 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 126}
    overlays = ['kelly']
