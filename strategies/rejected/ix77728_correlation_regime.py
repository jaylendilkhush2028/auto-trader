"""Backlog idea #77728 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: n 10 -> 12.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 77728
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: n 10 -> 12."
    source = "Sprint 2 variation of tested idea lap_493b3f41fdb7_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 302, 'q': 0.8, 'trend': 0, 'freq': 'W'}
    overlays = []
