"""Backlog idea #216327 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 378; QQQ -> SPY; GLD -> SHY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216327
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 378; QQQ -> SPY; GLD -> SHY."
    source = "Sprint 18 variation of tested idea lap_ad7df1e73a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SPY", "SHY"]
    trade_symbols = ["SPY", "SHY"]
    params = {'on': 'QQQ', 'trend': 200, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['SHY'], 'long_n': 378}
    overlays = ['crash_vol']
