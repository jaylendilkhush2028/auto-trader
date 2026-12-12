"""Backlog idea #216074 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 125; add overlay crash_vol.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216074
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 125; add overlay crash_vol."
    source = "Sprint 18 variation of tested idea lap_9ab5d539a0f3_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 125, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = ['kelly', 'crash_vol']
