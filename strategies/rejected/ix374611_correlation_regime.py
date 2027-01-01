"""Backlog idea #374611 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 2268 -> 1361; + scale out exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374611
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 2268 -> 1361; + scale out exit."
    source = "Sprint 14 variation of tested idea lap_bd76ee33bdc9_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SPY", "QLD"]
    trade_symbols = ["QLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 13, 'lookback': 1361, 'q': 0.8, 'trend': 0, 'freq': 'D'}
    overlays = ['scale_out']
