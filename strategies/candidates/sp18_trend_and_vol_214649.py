"""Backlog idea #216228 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: drop overlay crash_vol; long_n 252 -> 176; GLD -> TLT.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216228
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: drop overlay crash_vol; long_n 252 -> 176; GLD -> TLT."
    source = "Sprint 18 variation of tested idea lap_406f31a0ba15_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "TLT"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'long_n': 176}
    overlays = []
