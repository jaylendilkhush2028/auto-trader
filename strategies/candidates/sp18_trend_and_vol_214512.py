"""Backlog idea #216091 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 60; n 60 -> 75; long_n 126 -> 158.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216091
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: n 40 -> 60; n 60 -> 75; long_n 126 -> 158."
    source = "Sprint 18 variation of tested idea lap_e542c6816e83_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 140, 'n': 75, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 158}
    overlays = ['vol_target']
