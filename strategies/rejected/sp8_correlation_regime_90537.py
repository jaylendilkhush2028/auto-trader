"""Backlog idea #92327 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: SPY -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 92327
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: SPY -> TQQQ."
    source = "Sprint 8 variation of tested idea lap_612c5e7c1383_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "IEF", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 42, 'lookback': 126, 'q': 0.9, 'trend': 150, 'freq': 'D'}
    overlays = []
