"""Backlog idea #376475 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + breakeven exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376475
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + breakeven exit."
    source = "Sprint 11 variation of tested idea lap_18181b981226_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QLD"]
    trade_symbols = ["QLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 12, 'lookback': 315, 'q': 0.875, 'trend': 200, 'freq': 'W'}
    overlays = ['breakeven']
