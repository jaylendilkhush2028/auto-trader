"""Backlog idea #374614 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: n 10 -> 16; + kelly exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374614
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: n 10 -> 16; + kelly exit."
    source = "Sprint 17 variation of tested idea lap_97c00e1413ae_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD", "SPY"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 16, 'lookback': 302, 'q': 0.99, 'trend': 200, 'freq': 'W'}
    overlays = ['scale_out', 'crash_vol', 'kelly']
