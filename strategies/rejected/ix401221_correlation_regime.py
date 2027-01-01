"""Backlog idea #401221 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: trend 150 -> 240.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 401221
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: trend 150 -> 240."
    source = "Sprint 8 variation of tested idea lap_e0b9becc6064_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 240, 'freq': 'D'}
    overlays = ['crash_vol']
