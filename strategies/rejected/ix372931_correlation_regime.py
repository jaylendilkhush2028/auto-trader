"""Backlog idea #372931 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: freq D -> W; + atr filter exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372931
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: freq D -> W; + atr filter exit."
    source = "Sprint 8 variation of tested idea lap_b1ea82947c28_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "GLD"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 20, 'lookback': 630, 'q': 0.99, 'trend': 0, 'freq': 'W'}
    overlays = ['atr_size', 'atr_filter']
