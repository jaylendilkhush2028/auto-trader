"""Backlog idea #420635 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 529 -> 423.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 420635
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 529 -> 423."
    source = "Sprint 14 variation of tested idea lap_bc57b58293d9_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SPY", "SMH"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 423, 'q': 0.8, 'trend': 0, 'freq': 'D'}
    overlays = []
