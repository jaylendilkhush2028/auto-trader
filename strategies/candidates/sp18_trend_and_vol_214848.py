"""Backlog idea #216427 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; trend 200 -> 140.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216427
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; trend 200 -> 140."
    source = "Sprint 18 variation of tested idea lap_ad7df1e73a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SPY", "TLT"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'on': 'QQQ', 'trend': 140, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}
    overlays = ['crash_vol']
