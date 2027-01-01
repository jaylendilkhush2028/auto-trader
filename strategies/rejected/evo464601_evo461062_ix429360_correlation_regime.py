"""Backlog idea #464601 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: trend 100 -> 80 | mutation: add overlay (half size in high-volatility markets) | mutation: n 9 -> 4.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 464601
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: trend 100 -> 80 | mutation: add overlay (half size in high-volatility markets) | mutation: n 9 -> 4."
    source = "Sprint 2 variation of tested idea lap_e3ac99513b58_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "SPY"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}
    overlays = ['chandelier', 'crash_vol']
