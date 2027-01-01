"""Backlog idea #376539 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: n 15 -> 24.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376539
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: n 15 -> 24."
    source = "Sprint 11 variation of tested idea lap_7a4d1040fdbf_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "TLT", "QLD"]
    trade_symbols = ["QLD", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'TLT', 'n': 24, 'lookback': 504, 'q': 0.75, 'trend': 100, 'freq': 'W'}
    overlays = []
