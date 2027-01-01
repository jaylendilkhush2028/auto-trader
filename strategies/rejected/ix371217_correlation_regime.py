"""Backlog idea #371217 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + crash vol exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371217
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + crash vol exit."
    source = "Sprint 2 variation of tested idea lap_831772d7466d_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF"]
    trade_symbols = ["QQQ", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 454, 'q': 0.85, 'trend': 0, 'freq': 'D'}
    overlays = ['atr_size', 'crash_vol']
