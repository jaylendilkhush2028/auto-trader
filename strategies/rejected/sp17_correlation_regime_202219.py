"""Backlog idea #203796 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 17 (correlation_regime) variation: trend 100 -> 125; SPY -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 203796
    family = "correlation_regime"
    description = "correlation_regime | sprint 17 (correlation_regime) variation: trend 100 -> 125; SPY -> TQQQ."
    source = "Sprint 17 variation of tested idea lap_7c0452490c8b_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "SHY", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 106, 'q': 0.75, 'trend': 125, 'freq': 'W'}
    overlays = []
