"""Backlog idea #216130 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 80; trend 200 -> 140; QQQ -> SMH.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216130
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 80; trend 200 -> 140; QQQ -> SMH."
    source = "Sprint 18 variation of tested idea lap_ad7df1e73a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SPY", "SMH"]
    trade_symbols = ["SMH", "GLD"]
    params = {'on': 'QQQ', 'trend': 140, 'n': 80, 'risk_on': ['SMH'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
