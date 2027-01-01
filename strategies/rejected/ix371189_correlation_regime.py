"""Backlog idea #371189 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: q 0.425 -> 0.68.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371189
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: q 0.425 -> 0.68."
    source = "Sprint 11 variation of tested idea lap_cebc894465e5_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TLT", "GLD", "SPY"]
    trade_symbols = ["SPY", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'GLD', 'n': 30, 'lookback': 403, 'q': 0.68, 'trend': 150, 'freq': 'D'}
    overlays = ['vol_target', 'crash_vol']
