"""Backlog idea #216177 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 202.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216177
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 202."
    source = "Sprint 18 variation of tested idea lap_1e172471b402_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "SHY", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'trend': 300, 'n': 25, 'long_n': 202}
    overlays = []
