"""Backlog idea #371199 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 504 -> 806.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371199
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 504 -> 806."
    source = "Sprint 2 variation of tested idea lap_6a499b898f55_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "TLT"]
    trade_symbols = ["XLK", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'TLT', 'n': 15, 'lookback': 806, 'q': 0.75, 'trend': 80, 'freq': 'W'}
    overlays = ['vol_target']
