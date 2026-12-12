"""Backlog idea #216048 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: XLK -> TQQQ; long_n 252 -> 202; n 32 -> 16.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216048
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: XLK -> TQQQ; long_n 252 -> 202; n 32 -> 16."
    source = "Sprint 18 variation of tested idea lap_123b7201090a_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 16, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 202}
    overlays = ['atr_size']
