"""Backlog idea #216019 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay crash_vol; trend 200 -> 300; long_n 151 -> 226.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216019
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay crash_vol; trend 200 -> 300; long_n 151 -> 226."
    source = "Sprint 18 variation of tested idea lap_0edbdb8d8ff7_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 300, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 226}
    overlays = ['crash_vol']
