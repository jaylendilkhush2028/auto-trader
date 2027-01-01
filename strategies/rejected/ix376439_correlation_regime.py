"""Backlog idea #376439 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 252 -> 315.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376439
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 252 -> 315."
    source = "Sprint 2 variation of tested idea lap_e838172f6380_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD", "SMH", "QLD"]
    trade_symbols = ["QLD", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 30, 'lookback': 315, 'q': 0.9, 'trend': 188, 'freq': 'D'}
    overlays = ['atr_filter']
