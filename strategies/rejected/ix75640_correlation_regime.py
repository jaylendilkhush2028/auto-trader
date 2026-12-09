"""Backlog idea #75640 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 756 -> 1210.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 75640
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 756 -> 1210."
    source = "Sprint 2 variation of tested idea lap_ab3b23808866_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT", "SPY", "UPRO"]
    trade_symbols = ["UPRO", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 15, 'lookback': 1210, 'q': 0.99, 'trend': 70, 'freq': 'W'}
    overlays = ['crash_vol']
