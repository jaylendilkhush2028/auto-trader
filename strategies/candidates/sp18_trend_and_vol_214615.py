"""Backlog idea #216194 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay crash_vol; QQQ -> SSO; n 40 -> 80.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216194
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay crash_vol; QQQ -> SSO; n 40 -> 80."
    source = "Sprint 18 variation of tested idea lap_9ab5d539a0f3_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SSO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 80, 'risk_on': ['SSO'], 'risk_off': ['GLD']}
    overlays = ['kelly', 'crash_vol']
