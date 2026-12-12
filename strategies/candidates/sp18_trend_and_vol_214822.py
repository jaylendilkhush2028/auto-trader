"""Backlog idea #216401 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 32; GLD -> TLT; QQQ -> SPY.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216401
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 32; GLD -> TLT; QQQ -> SPY."
    source = "Sprint 18 variation of tested idea lap_ad7df1e73a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SPY", "TLT"]
    trade_symbols = ["SPY", "TLT"]
    params = {'on': 'QQQ', 'trend': 200, 'n': 32, 'risk_on': ['SPY'], 'risk_off': ['TLT']}
    overlays = ['crash_vol']
