"""Backlog idea #216402 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; long_n 252 -> 378; QQQ -> TQQQ.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216402
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: GLD -> TLT; long_n 252 -> 378; QQQ -> TQQQ."
    source = "Sprint 18 variation of tested idea lap_ab230bf24a31_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "TLT", "TQQQ"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 320, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'long_n': 378}
    overlays = ['atr_filter']
