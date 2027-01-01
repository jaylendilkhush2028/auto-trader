"""Backlog idea #376452 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 126 -> 76.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376452
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 126 -> 76."
    source = "Sprint 17 variation of tested idea lap_612c5e7c1383_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "IEF", "SPY", "TQQQ", "SHY", "UPRO"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 42, 'lookback': 76, 'q': 0.9, 'trend': 150, 'freq': 'D'}
    overlays = []
