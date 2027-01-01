"""Backlog idea #372991 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: q 0.6 -> 0.75.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372991
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: q 0.6 -> 0.75."
    source = "Sprint 2 variation of tested idea lap_42dacf07da9c_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY"]
    trade_symbols = ["XLY", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLY', 'risk_off': 'SHY', 'n': 15, 'lookback': 1210, 'q': 0.75, 'trend': 200, 'freq': 'D'}
    overlays = []
