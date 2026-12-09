"""Backlog idea #41958 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 3 (tactical_allocation) variation: QQQ -> TQQQ; long_n 252 -> 315; long_n 315 -> 158.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 41958
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 3 (tactical_allocation) variation: QQQ -> TQQQ; long_n 252 -> 315; long_n 315 -> 158."
    source = "Sprint 3 variation of tested idea lap_9fc5c22a407b_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 158}
    overlays = ['crash_vol']
