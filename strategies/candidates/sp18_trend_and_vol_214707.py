"""Backlog idea #216286 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay crash_vol; long_n 126 -> 189; drop overlay vol_target.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216286
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay crash_vol; long_n 126 -> 189; drop overlay vol_target."
    source = "Sprint 18 variation of tested idea lap_b5dea0206f62_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 150, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 189}
    overlays = ['crash_vol']
