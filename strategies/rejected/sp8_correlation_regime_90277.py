"""Backlog idea #92067 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: GLD -> TLT; DIA -> TQQQ; TQQQ -> UPRO.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 92067
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: GLD -> TLT; DIA -> TQQQ; TQQQ -> UPRO."
    source = "Sprint 8 variation of tested idea lap_c8a66b24c749_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO", "GLD", "DIA", "TLT", "TQQQ"]
    trade_symbols = ["UPRO", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 12, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}
    overlays = []
