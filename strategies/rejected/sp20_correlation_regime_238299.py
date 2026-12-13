"""Backlog idea #239856 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 20 (correlation_regime) variation: DIA -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 239856
    family = "correlation_regime"
    description = "correlation_regime | sprint 20 (correlation_regime) variation: DIA -> TQQQ."
    source = "Sprint 20 variation of tested idea lap_09049bcf2344_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "IEF", "DIA", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 17, 'lookback': 252, 'q': 0.85, 'trend': 0, 'freq': 'D'}
    overlays = []
