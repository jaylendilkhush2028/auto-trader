"""Backlog idea #216104 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 176; GLD -> TLT; n 40 -> 80.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216104
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: long_n 252 -> 176; GLD -> TLT; n 40 -> 80."
    source = "Sprint 18 variation of tested idea lap_7df5794973ef_trend_and_vol (rule: trend_and_vol)"
    symbols = ["SPY", "QQQ", "GLD", "TLT"]
    trade_symbols = []
    params = {'on': 'SPY', 'trend': 150, 'n': 80, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'long_n': 176}
    overlays = ['atr_size']
