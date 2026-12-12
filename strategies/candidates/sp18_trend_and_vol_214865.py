"""Backlog idea #216444 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; add overlay crash_vol; GLD -> IEF.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216444
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; add overlay crash_vol; GLD -> IEF."
    source = "Sprint 18 variation of tested idea lap_61632fa88a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "IEF"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = ['atr_filter', 'vol_target', 'crash_vol']
