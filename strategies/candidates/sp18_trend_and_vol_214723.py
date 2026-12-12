"""Backlog idea #216302 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 32 -> 48; n 48 -> 24; XLK -> XLY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216302
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 32 -> 48; n 48 -> 24; XLK -> XLY."
    source = "Sprint 18 variation of tested idea lap_123b7201090a_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "XLY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 24, 'risk_on': ['XLY'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
