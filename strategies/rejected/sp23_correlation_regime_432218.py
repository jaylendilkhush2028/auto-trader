"""Backlog idea #433972 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 23 (correlation_regime) variation: SHY -> GLD; DIA -> TQQQ; GLD -> TLT.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433972
    family = "correlation_regime"
    description = "correlation_regime | sprint 23 (correlation_regime) variation: SHY -> GLD; DIA -> TQQQ; GLD -> TLT."
    source = "Sprint 23 variation of tested idea lap_09049bcf2344_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "IEF", "DIA", "SHY", "GLD", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 17, 'lookback': 252, 'q': 0.85, 'trend': 0, 'freq': 'D'}
    overlays = []
