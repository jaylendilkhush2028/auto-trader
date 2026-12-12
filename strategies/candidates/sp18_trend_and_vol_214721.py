"""Backlog idea #216300 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 70; add overlay market_trend; SPY -> QLD.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216300
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 70; add overlay market_trend; SPY -> QLD."
    source = "Sprint 18 variation of tested idea lap_b7705b7b8442_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "QLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 70, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = ['atr_size', 'market_trend']
