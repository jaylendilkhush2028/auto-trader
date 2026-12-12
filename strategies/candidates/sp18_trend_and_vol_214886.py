"""Backlog idea #216465 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> QLD; GLD -> SHY; QLD -> TQQQ.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216465
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: QQQ -> QLD; GLD -> SHY; QLD -> TQQQ."
    source = "Sprint 18 variation of tested idea lap_9ab5d539a0f3_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "QLD", "SHY", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = ['kelly']
