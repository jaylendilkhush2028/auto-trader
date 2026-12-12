"""Backlog idea #216468 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 200 -> 300; SPY -> UPRO.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216468
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 200 -> 300; SPY -> UPRO."
    source = "Sprint 18 variation of tested idea lap_837528a76008_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "UPRO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 300, 'n': 64, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}
    overlays = []
