"""Backlog idea #216486 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> IEF; long_n 252 -> 176; trend 200 -> 100.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216486
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> IEF; long_n 252 -> 176; trend 200 -> 100."
    source = "Sprint 18 variation of tested idea lap_837528a76008_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "IEF"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 64, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'long_n': 176}
    overlays = []
