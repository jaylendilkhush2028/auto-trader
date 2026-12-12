"""Backlog idea #216185 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: SPY -> DIA; add overlay crash_vol; trend 200 -> 300.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216185
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: SPY -> DIA; add overlay crash_vol; trend 200 -> 300."
    source = "Sprint 18 variation of tested idea lap_0edbdb8d8ff7_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "DIA"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 300, 'n': 40, 'risk_on': ['DIA'], 'risk_off': ['GLD'], 'long_n': 151}
    overlays = ['crash_vol']
