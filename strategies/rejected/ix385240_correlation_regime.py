"""Backlog idea #385240 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: q 0.9 -> 0.99.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 385240
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: q 0.9 -> 0.99."
    source = "Sprint 2 variation of tested idea lap_85eb488b989d_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 20, 'lookback': 101, 'q': 0.99, 'trend': 150, 'freq': 'D'}
    overlays = []
