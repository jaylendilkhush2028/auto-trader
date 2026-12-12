"""Backlog idea #216413 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: drop overlay crash_vol; n 20 -> 10.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216413
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: drop overlay crash_vol; n 20 -> 10."
    source = "Sprint 18 variation of tested idea lap_a1c1360b556d_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "XLK", "GLD", "QQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 10, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = []
