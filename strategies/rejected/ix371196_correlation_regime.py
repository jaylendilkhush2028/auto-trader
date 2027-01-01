"""Backlog idea #371196 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: trend 225 -> 360.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371196
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: trend 225 -> 360."
    source = "Sprint 14 variation of tested idea lap_b911a33b0c0e_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    trade_symbols = ["QQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 403, 'q': 0.49, 'trend': 360, 'freq': 'D'}
    overlays = []
