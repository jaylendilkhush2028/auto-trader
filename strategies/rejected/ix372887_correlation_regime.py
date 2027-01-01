"""Backlog idea #372887 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + kelly exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372887
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + kelly exit."
    source = "Sprint 2 variation of tested idea lap_493b3f41fdb7_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SSO"]
    trade_symbols = ["SSO"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'cash', 'n': 10, 'lookback': 605, 'q': 0.8, 'trend': 0, 'freq': 'W'}
    overlays = ['kelly']
