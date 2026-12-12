"""Backlog idea #216133 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 25 -> 18; add overlay market_trend; GLD -> IEF.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216133
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 25 -> 18; add overlay market_trend; GLD -> IEF."
    source = "Sprint 18 variation of tested idea lap_84d5a2858676_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "IEF"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 18, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'long_n': 176}
    overlays = ['crash_vol', 'market_trend']
