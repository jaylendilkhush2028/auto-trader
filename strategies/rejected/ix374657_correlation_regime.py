"""Backlog idea #374657 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: q 0.63 -> 0.7875; + market trend exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374657
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: q 0.63 -> 0.7875; + market trend exit."
    source = "Sprint 14 variation of tested idea lap_e4a819132e63_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SPY"]
    trade_symbols = ["XLK"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'cash', 'n': 15, 'lookback': 202, 'q': 0.7875, 'trend': 0, 'freq': 'D'}
    overlays = ['market_trend']
