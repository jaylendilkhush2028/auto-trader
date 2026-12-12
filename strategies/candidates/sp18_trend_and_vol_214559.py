"""Backlog idea #216138 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216138
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> SHY; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_84d5a2858676_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SHY"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 25, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'long_n': 176}
    overlays = ['crash_vol', 'market_trend']
