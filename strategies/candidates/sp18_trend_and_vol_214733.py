"""Backlog idea #216312 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 151 -> 302; GLD -> TLT.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216312
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 151 -> 302; GLD -> TLT."
    source = "Sprint 18 variation of tested idea lap_0edbdb8d8ff7_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "TLT"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'long_n': 302}
    overlays = []
