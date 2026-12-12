"""Backlog idea #216118 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; trend 100 -> 50.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216118
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; trend 100 -> 50."
    source = "Sprint 18 variation of tested idea lap_6cb5fe9b4b41_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 50, 'n': 30, 'risk_on': ['XLK'], 'risk_off': ['SHY']}
    overlays = ['atr_size']
