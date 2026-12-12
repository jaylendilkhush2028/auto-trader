"""Backlog idea #216303 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 50; add overlay crash_vol.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216303
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 50; add overlay crash_vol."
    source = "Sprint 18 variation of tested idea lap_9fd8765355db_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 50, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
