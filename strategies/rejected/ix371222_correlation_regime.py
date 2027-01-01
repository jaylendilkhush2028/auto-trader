"""Backlog idea #371222 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: trend 100 -> 160; + breakeven exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371222
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: trend 100 -> 160; + breakeven exit."
    source = "Sprint 11 variation of tested idea lap_84d616aab6f5_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "SPY"]
    trade_symbols = ["SPY", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'IEF', 'n': 10, 'lookback': 605, 'q': 0.75, 'trend': 160, 'freq': 'W'}
    overlays = ['breakeven']
