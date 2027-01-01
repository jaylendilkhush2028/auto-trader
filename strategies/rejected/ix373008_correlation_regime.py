"""Backlog idea #373008 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + scale out exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 373008
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + scale out exit."
    source = "Sprint 17 variation of tested idea lap_69c2164ffd37_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY"]
    trade_symbols = ["XLK", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'SHY', 'n': 9, 'lookback': 101, 'q': 0.8, 'trend': 0, 'freq': 'W'}
    overlays = ['chandelier', 'scale_out']
