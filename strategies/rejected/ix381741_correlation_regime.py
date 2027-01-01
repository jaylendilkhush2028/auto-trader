"""Backlog idea #381741 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + market trend exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 381741
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + market trend exit."
    source = "Sprint 11 variation of tested idea lap_c85bf62778f3_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 8, 'lookback': 252, 'q': 0.875, 'trend': 100, 'freq': 'W'}
    overlays = ['market_trend']
