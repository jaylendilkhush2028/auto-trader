"""Backlog idea #372986 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 806 -> 484; + crash vol exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372986
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 806 -> 484; + crash vol exit."
    source = "Sprint 17 variation of tested idea lap_f84f314e886b_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "GLD", "IEF"]
    trade_symbols = ["QQQ", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 484, 'q': 0.85, 'trend': 100, 'freq': 'D'}
    overlays = ['crash_vol']
