"""Backlog idea #93059 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: IEF -> GLD; SPY -> UPRO.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 93059
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: IEF -> GLD; SPY -> UPRO."
    source = "Sprint 8 variation of tested idea lap_bc57b58293d9_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SPY", "GLD"]
    trade_symbols = ["UPRO", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}
    overlays = []
