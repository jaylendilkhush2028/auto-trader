"""Backlog idea #371181 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 504 -> 806.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371181
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 504 -> 806."
    source = "Sprint 2 variation of tested idea lap_29e0457dfb7a_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 8, 'lookback': 806, 'q': 0.85, 'trend': 0, 'freq': 'W'}
    overlays = ['atr_size']
