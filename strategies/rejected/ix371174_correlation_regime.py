"""Backlog idea #371174 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: q 0.85 -> 0.99.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371174
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: q 0.85 -> 0.99."
    source = "Sprint 2 variation of tested idea lap_b7d8537ae052_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY", "SHY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 403, 'q': 0.99, 'trend': 150, 'freq': 'D'}
    overlays = ['crash_vol']
