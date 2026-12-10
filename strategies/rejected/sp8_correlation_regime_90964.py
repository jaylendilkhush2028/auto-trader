"""Backlog idea #92754 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: XLK -> UPRO.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 92754
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: XLK -> UPRO."
    source = "Sprint 8 variation of tested idea lap_e4a819132e63_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SPY", "UPRO"]
    trade_symbols = ["UPRO"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 15, 'lookback': 162, 'q': 0.9, 'trend': 0, 'freq': 'D'}
    overlays = []
