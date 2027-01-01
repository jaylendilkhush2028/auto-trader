"""Backlog idea #372963 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: n 5 -> 3.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372963
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: n 5 -> 3."
    source = "Sprint 14 variation of tested idea lap_f285a37ab6dc_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY", "GLD", "SMH", "SHY"]
    trade_symbols = ["SMH", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 3, 'lookback': 202, 'q': 0.7, 'trend': 125, 'freq': 'W'}
    overlays = ['atr_size']
