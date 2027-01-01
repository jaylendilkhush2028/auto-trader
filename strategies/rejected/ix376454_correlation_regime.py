"""Backlog idea #376454 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + scale out exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376454
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + scale out exit."
    source = "Sprint 14 variation of tested idea lap_f84f314e886b_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "GLD", "IEF", "QLD"]
    trade_symbols = ["QLD", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 10, 'lookback': 403, 'q': 0.99, 'trend': 100, 'freq': 'D'}
    overlays = ['scale_out']
