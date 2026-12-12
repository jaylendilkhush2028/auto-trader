"""Backlog idea #216266 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: SPY -> IWM; n 40 -> 28.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216266
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: SPY -> IWM; n 40 -> 28."
    source = "Sprint 18 variation of tested idea lap_b7705b7b8442_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "GLD", "IWM"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 28, 'risk_on': ['IWM'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
