"""Backlog idea #204306 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 17 (correlation_regime) variation: trend 150 -> 225; SPY -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 204306
    family = "correlation_regime"
    description = "correlation_regime | sprint 17 (correlation_regime) variation: trend 150 -> 225; SPY -> TQQQ."
    source = "Sprint 17 variation of tested idea lap_e0b9becc6064_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 225, 'freq': 'D'}
    overlays = ['crash_vol']
