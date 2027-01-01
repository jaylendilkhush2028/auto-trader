"""Backlog idea #371118 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: freq W -> D.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371118
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: freq W -> D."
    source = "Sprint 20 variation of tested idea lap_f285a37ab6dc_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY", "GLD", "SMH"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 202, 'q': 0.49, 'trend': 125, 'freq': 'D'}
    overlays = ['atr_size']
