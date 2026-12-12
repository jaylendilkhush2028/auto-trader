"""Backlog idea #216201 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 20 -> 14; XLK -> IWM.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216201
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 20 -> 14; XLK -> IWM."
    source = "Sprint 18 variation of tested idea lap_babf06b55339_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "IWM"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 14, 'risk_on': ['IWM'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
