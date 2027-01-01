"""Backlog idea #371131 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 322 -> 402.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371131
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 322 -> 402."
    source = "Sprint 11 variation of tested idea lap_b911a33b0c0e_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 402, 'q': 0.7, 'trend': 150, 'freq': 'D'}
    overlays = ['market_trend']
