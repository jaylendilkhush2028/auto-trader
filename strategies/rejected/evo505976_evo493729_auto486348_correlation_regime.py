"""Backlog idea #505976 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | variation: IEF -> GLD | mutation: add overlay (half size in high-volatility markets) | mutation: n 9 -> 4.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 505976
    family = "correlation_regime"
    description = "correlation_regime | variation: IEF -> GLD | mutation: add overlay (half size in high-volatility markets) | mutation: n 9 -> 4."
    source = "Sprint 2 variation of tested idea lap_e3ac99513b58_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}
    overlays = ['chandelier', 'crash_vol']
