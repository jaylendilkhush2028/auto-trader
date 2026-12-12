"""Backlog idea #216136 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: drop overlay crash_vol; n 40 -> 60; QQQ -> DIA.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216136
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: drop overlay crash_vol; n 40 -> 60; QQQ -> DIA."
    source = "Sprint 18 variation of tested idea lap_ad7df1e73a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SPY", "DIA"]
    trade_symbols = ["DIA", "GLD"]
    params = {'on': 'QQQ', 'trend': 200, 'n': 60, 'risk_on': ['DIA'], 'risk_off': ['GLD']}
    overlays = []
