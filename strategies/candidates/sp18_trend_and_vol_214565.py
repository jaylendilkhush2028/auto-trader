"""Backlog idea #216144 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 150; long_n 198 -> 248; GLD -> SHY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216144
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 150; long_n 198 -> 248; GLD -> SHY."
    source = "Sprint 18 variation of tested idea lap_1ff913ae5427_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 150, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'long_n': 248}
    overlays = ['crash_vol', 'atr_size']
