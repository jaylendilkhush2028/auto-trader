"""Backlog idea #216292 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; QQQ -> XLK; add overlay market_trend.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216292
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; QQQ -> XLK; add overlay market_trend."
    source = "Sprint 18 variation of tested idea lap_e542c6816e83_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "TLT", "XLK"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 140, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'long_n': 126}
    overlays = ['vol_target', 'market_trend']
