"""Backlog idea #216365 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 28; GLD -> TLT; long_n 252 -> 315.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216365
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 28; GLD -> TLT; long_n 252 -> 315."
    source = "Sprint 18 variation of tested idea lap_9fc5c22a407b_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "TLT"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 28, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'long_n': 315}
    overlays = ['crash_vol']
