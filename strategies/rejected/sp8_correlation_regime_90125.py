"""Backlog idea #91915 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: DIA -> TQQQ; lookback 176 -> 123.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 91915
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: DIA -> TQQQ; lookback 176 -> 123."
    source = "Sprint 8 variation of tested idea lap_2884d215eb2d_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TLT", "TQQQ", "UPRO", "DIA"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 123, 'q': 0.9, 'trend': 0, 'freq': 'D'}
    overlays = []
