"""Backlog idea #371119 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 1134 -> 680; + chandelier exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371119
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 1134 -> 680; + chandelier exit."
    source = "Sprint 17 variation of tested idea lap_bd76ee33bdc9_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SPY", "SMH"]
    trade_symbols = ["SMH"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 13, 'lookback': 680, 'q': 0.8, 'trend': 0, 'freq': 'D'}
    overlays = ['chandelier']
