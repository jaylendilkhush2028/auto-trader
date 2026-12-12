"""Backlog idea #216378 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 200; long_n 151 -> 189.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216378
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 200; long_n 151 -> 189."
    source = "Sprint 18 variation of tested idea lap_8c2b94e9699d_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 30, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 189}
    overlays = []
