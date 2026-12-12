"""Backlog idea #216149 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 504; trend 100 -> 80; n 25 -> 18.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216149
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 504; trend 100 -> 80; n 25 -> 18."
    source = "Sprint 18 variation of tested idea lap_fd023814c4b5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 80, 'n': 18, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 504}
    overlays = ['atr_size']
