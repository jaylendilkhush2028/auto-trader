"""Backlog idea #91993 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: DIA -> TQQQ; SHY -> TLT.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 91993
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: DIA -> TQQQ; SHY -> TLT."
    source = "Sprint 8 variation of tested idea lap_09049bcf2344_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "IEF", "DIA", "SHY", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 17, 'lookback': 252, 'q': 0.85, 'trend': 0, 'freq': 'D'}
    overlays = []
