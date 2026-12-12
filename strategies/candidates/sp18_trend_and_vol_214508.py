"""Backlog idea #216087 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 150; QQQ -> SPY; long_n 252 -> 176.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216087
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: trend 100 -> 150; QQQ -> SPY; long_n 252 -> 176."
    source = "Sprint 18 variation of tested idea lap_fd023814c4b5_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 150, 'n': 25, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 176}
    overlays = ['atr_size']
