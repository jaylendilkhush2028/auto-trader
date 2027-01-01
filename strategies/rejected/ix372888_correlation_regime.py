"""Backlog idea #372888 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: n 8 -> 5; + atr size exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372888
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: n 8 -> 5; + atr size exit."
    source = "Sprint 14 variation of tested idea lap_c6b3c74409cd_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TLT", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'IEF', 'n': 5, 'lookback': 199, 'q': 0.792, 'trend': 188, 'freq': 'D'}
    overlays = ['crash_vol', 'atr_size']
