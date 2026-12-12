"""Backlog idea #216495 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> SSO; n 25 -> 50; long_n 176 -> 264.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216495
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> SSO; n 25 -> 50; long_n 176 -> 264."
    source = "Sprint 18 variation of tested idea lap_84d5a2858676_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SSO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['GLD'], 'long_n': 264}
    overlays = ['crash_vol']
