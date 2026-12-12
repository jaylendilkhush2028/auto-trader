"""Backlog idea #216148 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 25 -> 50; add overlay vol_target.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216148
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 25 -> 50; add overlay vol_target."
    source = "Sprint 18 variation of tested idea lap_1e172471b402_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "SHY", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'trend': 300, 'n': 50}
    overlays = ['vol_target']
