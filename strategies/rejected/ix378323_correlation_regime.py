"""Backlog idea #378323 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 806 -> 484.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 378323
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 806 -> 484."
    source = "Sprint 17 variation of tested idea lap_93208931bcbe_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "UPRO"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 15, 'lookback': 484, 'q': 0.85, 'trend': 0, 'freq': 'D'}
    overlays = []
