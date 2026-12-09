"""Backlog idea #41955 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 3 (tactical_allocation) variation: SPY -> QLD.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 41955
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 3 (tactical_allocation) variation: SPY -> QLD."
    source = "Sprint 3 variation of tested idea lap_406f31a0ba15_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "QLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
