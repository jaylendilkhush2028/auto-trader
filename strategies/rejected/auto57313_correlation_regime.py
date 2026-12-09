"""Backlog idea #57313 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | variation: trend 188 -> 235; add overlay crash_vol.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57313
    family = "correlation_regime"
    description = "correlation_regime | variation: trend 188 -> 235; add overlay crash_vol."
    source = "Sprint 2 variation of tested idea lap_b7d8537ae052_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "UPRO", "SPY"]
    trade_symbols = ["UPRO", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 15, 'lookback': 403, 'q': 0.85, 'trend': 235, 'freq': 'D'}
    overlays = ['crash_vol']
