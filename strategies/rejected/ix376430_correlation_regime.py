"""Backlog idea #376430 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: n 12 -> 7; + scale out exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376430
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: n 12 -> 7; + scale out exit."
    source = "Sprint 14 variation of tested idea lap_6ca8ded59fc0_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "QQQ", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 7, 'lookback': 1210, 'q': 0.6, 'trend': 200, 'freq': 'D'}
    overlays = ['scale_out']
