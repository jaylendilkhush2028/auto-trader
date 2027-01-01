"""Backlog idea #372957 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: n 10 -> 16.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372957
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: n 10 -> 16."
    source = "Sprint 8 variation of tested idea lap_f3b755f58643_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY", "UPRO"]
    trade_symbols = ["UPRO", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 16, 'lookback': 252, 'q': 0.7, 'trend': 100, 'freq': 'W'}
    overlays = []
