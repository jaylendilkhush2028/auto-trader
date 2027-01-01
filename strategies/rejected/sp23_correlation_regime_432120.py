"""Backlog idea #433874 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 23 (correlation_regime) variation: q 0.8 -> 0.64; QQQ -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433874
    family = "correlation_regime"
    description = "correlation_regime | sprint 23 (correlation_regime) variation: q 0.8 -> 0.64; QQQ -> TQQQ."
    source = "Sprint 23 variation of tested idea lap_194696aa0ce0_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 252, 'q': 0.64, 'trend': 250, 'freq': 'D'}
    overlays = ['crash_vol', 'atr_filter']
