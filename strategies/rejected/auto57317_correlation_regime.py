"""Backlog idea #57317 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | variation: trend 150 -> 188; lookback 63 -> 79; lookback 79 -> 158.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57317
    family = "correlation_regime"
    description = "correlation_regime | variation: trend 150 -> 188; lookback 63 -> 79; lookback 79 -> 158."
    source = "Sprint 2 variation of tested idea lap_d4be9416fe4c_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "QLD", "GLD"]
    trade_symbols = ["QLD", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 13, 'lookback': 158, 'q': 0.9, 'trend': 188, 'freq': 'D'}
    overlays = []
