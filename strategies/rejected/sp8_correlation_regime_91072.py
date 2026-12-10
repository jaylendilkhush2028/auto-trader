"""Backlog idea #92862 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: SPY -> TQQQ; lookback 199 -> 298.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 92862
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: SPY -> TQQQ; lookback 199 -> 298."
    source = "Sprint 8 variation of tested idea lap_c6b3c74409cd_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 8, 'lookback': 298, 'q': 0.99, 'trend': 188, 'freq': 'D'}
    overlays = ['crash_vol']
