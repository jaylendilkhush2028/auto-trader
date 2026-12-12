"""Backlog idea #216432 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 200; GLD -> IEF.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216432
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 200; GLD -> IEF."
    source = "Sprint 18 variation of tested idea lap_8ca4f3008f85_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "IEF"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 30, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = ['crash_vol']
