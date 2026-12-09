"""Backlog idea #91981 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: SPY -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 91981
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: SPY -> TQQQ."
    source = "Sprint 8 variation of tested idea lap_bd76ee33bdc9_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SPY"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 13, 'lookback': 1134, 'q': 0.8, 'trend': 0, 'freq': 'D'}
    overlays = []
