"""Backlog idea #216218 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 202; long_n 202 -> 404; QQQ -> XLK.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216218
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 202; long_n 202 -> 404; QQQ -> XLK."
    source = "Sprint 18 variation of tested idea lap_ad7df1e73a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SPY", "XLK"]
    trade_symbols = ["XLK", "GLD"]
    params = {'on': 'QQQ', 'trend': 200, 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 404}
    overlays = ['crash_vol']
