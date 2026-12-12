"""Backlog idea #216469 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 28.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216469
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 28."
    source = "Sprint 18 variation of tested idea lap_5cf4011fe7f5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'QQQ', 'trend': 200, 'n': 28, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = ['vol_target']
