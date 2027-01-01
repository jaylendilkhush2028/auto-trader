"""Backlog idea #371156 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: n 20 -> 12.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371156
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: n 20 -> 12."
    source = "Sprint 14 variation of tested idea lap_e0b9becc6064_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY"]
    trade_symbols = ["SPY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'cash', 'n': 12, 'lookback': 126, 'q': 0.99, 'trend': 150, 'freq': 'D'}
    overlays = ['crash_vol']
