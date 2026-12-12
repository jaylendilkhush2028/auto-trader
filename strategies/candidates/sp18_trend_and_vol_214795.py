"""Backlog idea #216374 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 32; QQQ -> SSO; trend 100 -> 150.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216374
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 32; QQQ -> SSO; trend 100 -> 150."
    source = "Sprint 18 variation of tested idea lap_940828a16b29_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SSO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 150, 'n': 32, 'risk_on': ['SSO'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
