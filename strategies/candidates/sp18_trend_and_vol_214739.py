"""Backlog idea #216318 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; add overlay crash_vol; SPY -> XLY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216318
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; add overlay crash_vol; SPY -> XLY."
    source = "Sprint 18 variation of tested idea lap_1e172471b402_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "SHY", "GLD", "XLY"]
    trade_symbols = []
    params = {'on': 'SPY', 'risk_on': ['XLY'], 'risk_off': ['GLD'], 'trend': 300, 'n': 25}
    overlays = ['vol_target', 'crash_vol']
