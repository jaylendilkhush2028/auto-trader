"""Backlog idea #168544 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 14 (correlation_regime) variation: DIA -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 168544
    family = "correlation_regime"
    description = "correlation_regime | sprint 14 (correlation_regime) variation: DIA -> TQQQ."
    source = "Sprint 14 variation of tested idea lap_400d3c794415_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 202, 'q': 0.9, 'trend': 0, 'freq': 'D'}
    overlays = []
