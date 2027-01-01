"""Backlog idea #372942 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + breakeven exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372942
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + breakeven exit."
    source = "Sprint 8 variation of tested idea lap_194696aa0ce0_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "SPY"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.448, 'trend': 250, 'freq': 'D'}
    overlays = ['crash_vol', 'atr_filter', 'breakeven']
