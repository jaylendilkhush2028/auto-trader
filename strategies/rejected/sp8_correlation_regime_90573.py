"""Backlog idea #92363 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: XLK -> TQQQ; n 15 -> 12.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 92363
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: XLK -> TQQQ; n 15 -> 12."
    source = "Sprint 8 variation of tested idea lap_e4a819132e63_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 162, 'q': 0.9, 'trend': 0, 'freq': 'D'}
    overlays = []
