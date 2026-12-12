"""Backlog idea #216514 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 32; QQQ -> QLD; n 32 -> 16.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216514
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 32; QQQ -> QLD; n 32 -> 16."
    source = "Sprint 18 variation of tested idea lap_7df5794973ef_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "QLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 150, 'n': 16, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = ['atr_size']
