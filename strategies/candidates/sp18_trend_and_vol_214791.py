"""Backlog idea #216370 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; n 40 -> 20; trend 120 -> 96.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216370
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; n 40 -> 20; trend 120 -> 96."
    source = "Sprint 18 variation of tested idea lap_81e4a6033182_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 96, 'n': 20, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = ['atr_size', 'vol_target']
