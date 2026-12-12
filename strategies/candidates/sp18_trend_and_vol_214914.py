"""Backlog idea #216493 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; long_n 252 -> 378.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216493
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; long_n 252 -> 378."
    source = "Sprint 18 variation of tested idea lap_1e172471b402_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "SHY", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'trend': 300, 'n': 25, 'long_n': 378}
    overlays = []
