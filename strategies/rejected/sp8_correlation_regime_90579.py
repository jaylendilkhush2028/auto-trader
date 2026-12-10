"""Backlog idea #92369 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: lookback 252 -> 126; lookback 126 -> 63; SPY -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 92369
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: lookback 252 -> 126; lookback 126 -> 63; SPY -> TQQQ."
    source = "Sprint 8 variation of tested idea lap_88330c8e998a_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "UPRO", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 63, 'q': 0.9, 'trend': 150, 'freq': 'D'}
    overlays = ['crash_vol']
