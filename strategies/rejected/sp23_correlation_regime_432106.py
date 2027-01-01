"""Backlog idea #433860 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 23 (correlation_regime) variation: lookback 806 -> 564; SPY -> SSO.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433860
    family = "correlation_regime"
    description = "correlation_regime | sprint 23 (correlation_regime) variation: lookback 806 -> 564; SPY -> SSO."
    source = "Sprint 23 variation of tested idea lap_93208931bcbe_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "SSO"]
    trade_symbols = ["SSO", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'SHY', 'n': 15, 'lookback': 564, 'q': 0.85, 'trend': 0, 'freq': 'D'}
    overlays = []
