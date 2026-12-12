"""Backlog idea #216043 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; add overlay crash_vol; long_n 252 -> 315.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216043
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; add overlay crash_vol; long_n 252 -> 315."
    source = "Sprint 18 variation of tested idea lap_6fb8ddf34c51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 200, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'long_n': 315}
    overlays = ['atr_size', 'crash_vol']
