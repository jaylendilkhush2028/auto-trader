"""Backlog idea #216030 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: SPY -> DIA; DIA -> QLD; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216030
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: SPY -> DIA; DIA -> QLD; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_0edbdb8d8ff7_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "DIA", "QLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'long_n': 151}
    overlays = ['market_trend']
