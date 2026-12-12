"""Backlog idea #216045 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: drop overlay crash_vol; add overlay vol_target; long_n 198 -> 396.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216045
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: drop overlay crash_vol; add overlay vol_target; long_n 198 -> 396."
    source = "Sprint 18 variation of tested idea lap_1ff913ae5427_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 396}
    overlays = ['atr_size', 'vol_target']
