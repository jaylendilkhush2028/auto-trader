"""Backlog idea #376489 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: q 0.8 -> 0.99.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376489
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: q 0.8 -> 0.99."
    source = "Sprint 11 variation of tested idea lap_bc57b58293d9_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SPY", "TLT", "SSO"]
    trade_symbols = ["SSO", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'n': 15, 'lookback': 529, 'q': 0.99, 'trend': 0, 'freq': 'D'}
    overlays = ['crash_vol']
