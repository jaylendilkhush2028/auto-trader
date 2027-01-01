"""Backlog idea #376423 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + market trend exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376423
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + market trend exit."
    source = "Sprint 2 variation of tested idea lap_9224af917263_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD", "IEF", "QLD"]
    trade_symbols = ["QLD", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 5, 'lookback': 252, 'q': 0.6, 'trend': 200, 'freq': 'W'}
    overlays = ['scale_out', 'market_trend']
