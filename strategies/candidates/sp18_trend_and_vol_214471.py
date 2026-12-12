"""Backlog idea #216050 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; trend 100 -> 80; SPY -> IWM.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216050
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; trend 100 -> 80; SPY -> IWM."
    source = "Sprint 18 variation of tested idea lap_8c2b94e9699d_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "TLT", "IWM"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 80, 'n': 30, 'risk_on': ['IWM'], 'risk_off': ['TLT'], 'long_n': 151}
    overlays = []
