"""Backlog idea #216249 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 176; GLD -> SHY; n 32 -> 22.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216249
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 176; GLD -> SHY; n 32 -> 22."
    source = "Sprint 18 variation of tested idea lap_123b7201090a_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 22, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'long_n': 176}
    overlays = ['atr_size']
