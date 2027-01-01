"""Backlog idea #433868 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 23 (correlation_regime) variation: SPY -> UPRO; n 12 -> 18.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433868
    family = "correlation_regime"
    description = "correlation_regime | sprint 23 (correlation_regime) variation: SPY -> UPRO; n 12 -> 18."
    source = "Sprint 23 variation of tested idea lap_d51a863fe5fe_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO"]
    trade_symbols = ["UPRO", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 18, 'lookback': 252, 'q': 0.75, 'trend': 100, 'freq': 'D'}
    overlays = []
