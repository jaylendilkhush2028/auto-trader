"""Backlog idea #92735 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: add overlay crash_vol; DIA -> TQQQ; n 15 -> 30.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 92735
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: add overlay crash_vol; DIA -> TQQQ; n 15 -> 30."
    source = "Sprint 8 variation of tested idea lap_2884d215eb2d_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TLT", "TQQQ", "UPRO", "DIA"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 30, 'lookback': 176, 'q': 0.9, 'trend': 0, 'freq': 'D'}
    overlays = ['crash_vol']
