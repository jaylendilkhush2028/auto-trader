"""Backlog idea #372842 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + atr filter exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372842
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + atr filter exit."
    source = "Sprint 17 variation of tested idea lap_8f63d915a00f_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TLT", "SSO", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 22, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}
    overlays = ['scale_out', 'atr_filter']
