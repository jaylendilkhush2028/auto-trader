"""Backlog idea #381879 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + crash vol exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 381879
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + crash vol exit."
    source = "Sprint 8 variation of tested idea lap_b911a33b0c0e_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 403, 'q': 0.7, 'trend': 150, 'freq': 'D'}
    overlays = ['crash_vol']
