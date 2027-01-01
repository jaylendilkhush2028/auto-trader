"""Backlog idea #433853 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 23 (correlation_regime) variation: SPY -> UPRO.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433853
    family = "correlation_regime"
    description = "correlation_regime | sprint 23 (correlation_regime) variation: SPY -> UPRO."
    source = "Sprint 23 variation of tested idea lap_e1a5119b10c3_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "SHY", "UPRO"]
    trade_symbols = ["UPRO", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 176, 'q': 0.9, 'trend': 144, 'freq': 'D'}
    overlays = []
