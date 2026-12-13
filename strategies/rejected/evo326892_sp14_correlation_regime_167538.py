"""Backlog idea #326892 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 14 (correlation_regime) variation: SPY -> XLY; XLY -> SMH; SMH -> TQQQ | mutation: add overlay (half size in high-volatility markets).
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 326892
    family = "correlation_regime"
    description = "correlation_regime | sprint 14 (correlation_regime) variation: SPY -> XLY; XLY -> SMH; SMH -> TQQQ | mutation: add overlay (half size in high-volatility markets)."
    source = "Sprint 14 variation of tested idea lap_bc57b58293d9_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SPY", "SMH"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}
    overlays = ['crash_vol']
