"""Backlog idea #204086 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 17 (correlation_regime) variation: QQQ -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 204086
    family = "correlation_regime"
    description = "correlation_regime | sprint 17 (correlation_regime) variation: QQQ -> TQQQ."
    source = "Sprint 17 variation of tested idea lap_2a96e624d4d3_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "GLD", "TLT", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 70, 'freq': 'D'}
    overlays = ['chandelier', 'crash_vol']
