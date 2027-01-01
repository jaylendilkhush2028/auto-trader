"""Backlog idea #371190 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: freq D -> W.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371190
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: freq D -> W."
    source = "Sprint 8 variation of tested idea lap_88330c8e998a_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "UPRO", "SPY"]
    trade_symbols = ["SPY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'cash', 'n': 10, 'lookback': 202, 'q': 0.99, 'trend': 105, 'freq': 'W'}
    overlays = ['crash_vol']
