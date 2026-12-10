"""Backlog idea #92482 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: DIA -> UPRO; trend 200 -> 250; lookback 126 -> 252.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 92482
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: DIA -> UPRO; trend 200 -> 250; lookback 126 -> 252."
    source = "Sprint 8 variation of tested idea lap_c8a66b24c749_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO", "GLD", "DIA"]
    trade_symbols = ["UPRO", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 12, 'lookback': 252, 'q': 0.8, 'trend': 250, 'freq': 'W'}
    overlays = []
