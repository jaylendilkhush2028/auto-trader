"""Backlog idea #216436 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> IEF; trend 200 -> 100; n 40 -> 32.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216436
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> IEF; trend 200 -> 100; n 40 -> 32."
    source = "Sprint 18 variation of tested idea lap_ad7df1e73a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SPY", "IEF"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'on': 'QQQ', 'trend': 100, 'n': 32, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}
    overlays = ['crash_vol']
