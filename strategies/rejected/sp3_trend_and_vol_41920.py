"""Backlog idea #41920 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 3 (tactical_allocation) variation: QQQ -> SSO; SSO -> TQQQ.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 41920
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 3 (tactical_allocation) variation: QQQ -> SSO; SSO -> TQQQ."
    source = "Sprint 3 variation of tested idea lap_84d5a2858676_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "SSO", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 25, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 176}
    overlays = ['crash_vol']
