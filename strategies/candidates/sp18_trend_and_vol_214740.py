"""Backlog idea #216319 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 126; GLD -> SHY; long_n 126 -> 158.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216319
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 126; GLD -> SHY; long_n 126 -> 158."
    source = "Sprint 18 variation of tested idea lap_8ca4f3008f85_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 30, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'long_n': 158}
    overlays = ['crash_vol']
