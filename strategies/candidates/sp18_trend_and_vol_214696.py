"""Backlog idea #216275 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 50; add overlay vol_target; trend 320 -> 480.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216275
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 50; add overlay vol_target; trend 320 -> 480."
    source = "Sprint 18 variation of tested idea lap_ab230bf24a31_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 480, 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = ['atr_filter', 'vol_target']
