"""Backlog idea #374622 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + crash vol exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374622
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + crash vol exit."
    source = "Sprint 8 variation of tested idea lap_e1e441a60e9f_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 112, 'freq': 'W'}
    overlays = ['atr_size', 'crash_vol']
