"""Backlog idea #57187 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | variation: lookback 252 -> 378.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57187
    family = "correlation_regime"
    description = "correlation_regime | variation: lookback 252 -> 378."
    source = "Sprint 2 variation of tested idea lap_d4be9416fe4c_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "UPRO"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 13, 'lookback': 378, 'q': 0.72, 'trend': 150, 'freq': 'D'}
    overlays = ['crash_vol']
