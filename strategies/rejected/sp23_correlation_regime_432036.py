"""Backlog idea #433790 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 23 (correlation_regime) variation: SPY -> SMH; SHY -> TLT; TLT -> SHY.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433790
    family = "correlation_regime"
    description = "correlation_regime | sprint 23 (correlation_regime) variation: SPY -> SMH; SHY -> TLT; TLT -> SHY."
    source = "Sprint 23 variation of tested idea lap_d4be9416fe4c_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "SMH", "TLT"]
    trade_symbols = ["SMH", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 13, 'lookback': 126, 'q': 0.9, 'trend': 150, 'freq': 'D'}
    overlays = []
