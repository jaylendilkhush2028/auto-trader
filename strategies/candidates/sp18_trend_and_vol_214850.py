"""Backlog idea #216429 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 320 -> 640; QQQ -> SMH; add overlay crash_vol.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216429
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 320 -> 640; QQQ -> SMH; add overlay crash_vol."
    source = "Sprint 18 variation of tested idea lap_ab230bf24a31_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SMH"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 640, 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['GLD']}
    overlays = ['atr_filter', 'crash_vol']
