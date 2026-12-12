"""Backlog idea #216449 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; QQQ -> XLK; long_n 252 -> 504.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216449
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; QQQ -> XLK; long_n 252 -> 504."
    source = "Sprint 18 variation of tested idea lap_9fc5c22a407b_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "XLK"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 504}
    overlays = ['crash_vol', 'vol_target']
