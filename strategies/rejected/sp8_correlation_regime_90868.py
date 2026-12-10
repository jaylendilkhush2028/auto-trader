"""Backlog idea #92658 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: SPY -> TQQQ; IEF -> GLD.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 92658
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: SPY -> TQQQ; IEF -> GLD."
    source = "Sprint 8 variation of tested idea lap_1f38f8419c38_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 6, 'lookback': 252, 'q': 0.9, 'trend': 240, 'freq': 'D'}
    overlays = ['crash_vol', 'breakeven']
