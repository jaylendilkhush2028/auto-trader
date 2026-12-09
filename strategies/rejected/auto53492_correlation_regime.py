"""Backlog idea #53492 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | variation: SPY -> QLD.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53492
    family = "correlation_regime"
    description = "correlation_regime | variation: SPY -> QLD."
    source = "Sprint 2 variation of tested idea lap_d4be9416fe4c_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "QLD"]
    trade_symbols = ["QLD", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 13, 'lookback': 70, 'q': 0.9, 'trend': 150, 'freq': 'D'}
    overlays = []
