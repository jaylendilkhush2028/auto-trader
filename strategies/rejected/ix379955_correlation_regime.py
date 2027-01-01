"""Backlog idea #379955 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: lookback 176 -> 141.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 379955
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: lookback 176 -> 141."
    source = "Sprint 11 variation of tested idea lap_e2393a91d713_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SHY", "SPY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 141, 'q': 0.6, 'trend': 312, 'freq': 'W'}
    overlays = ['crash_vol']
