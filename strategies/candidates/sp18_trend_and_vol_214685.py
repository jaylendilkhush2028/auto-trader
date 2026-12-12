"""Backlog idea #216264 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; n 20 -> 40; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216264
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; n 20 -> 40; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_a1c1360b556d_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "QQQ", "TLT"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}
    overlays = ['crash_vol', 'market_trend']
