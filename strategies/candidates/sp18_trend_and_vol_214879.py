"""Backlog idea #216458 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 315; long_n 315 -> 252; QQQ -> UPRO.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216458
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 315; long_n 315 -> 252; QQQ -> UPRO."
    source = "Sprint 18 variation of tested idea lap_940828a16b29_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "UPRO"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'long_n': 252}
    overlays = ['atr_size']
