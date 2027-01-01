"""Backlog idea #371225 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: q 0.7 -> 0.875.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371225
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: q 0.7 -> 0.875."
    source = "Sprint 8 variation of tested idea lap_9aab45c25949_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'cash', 'n': 12, 'lookback': 353, 'q': 0.875, 'trend': 225, 'freq': 'D'}
    overlays = ['crash_vol']
