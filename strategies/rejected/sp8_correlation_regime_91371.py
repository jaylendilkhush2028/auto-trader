"""Backlog idea #93161 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: lookback 176 -> 141; XLK -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 93161
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: lookback 176 -> 141; XLK -> TQQQ."
    source = "Sprint 8 variation of tested idea lap_ec9294bae5a1_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 141, 'q': 0.7, 'trend': 200, 'freq': 'W'}
    overlays = ['crash_vol']
