"""Backlog idea #168911 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 14 (correlation_regime) variation: DIA -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 168911
    family = "correlation_regime"
    description = "correlation_regime | sprint 14 (correlation_regime) variation: DIA -> TQQQ."
    source = "Sprint 14 variation of tested idea lap_c8a66b24c749_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO", "GLD", "DIA", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}
    overlays = []
