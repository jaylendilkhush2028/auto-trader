"""Backlog idea #371202 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: n 15 -> 12; + breakeven exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371202
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: n 15 -> 12; + breakeven exit."
    source = "Sprint 17 variation of tested idea lap_93208931bcbe_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "UPRO"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 12, 'lookback': 806, 'q': 0.68, 'trend': 0, 'freq': 'D'}
    overlays = ['breakeven']
