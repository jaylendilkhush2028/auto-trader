"""Backlog idea #216434 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; trend 100 -> 50; long_n 252 -> 378.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216434
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; trend 100 -> 50; long_n 252 -> 378."
    source = "Sprint 18 variation of tested idea lap_a1c1360b556d_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "QQQ", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 50, 'n': 20, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'long_n': 378}
    overlays = ['crash_vol']
