"""Backlog idea #372898 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: trend 100 -> 80; + market trend exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372898
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: trend 100 -> 80; + market trend exit."
    source = "Sprint 8 variation of tested idea lap_73ea5c94cf75_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD"]
    trade_symbols = ["SPY", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'GLD', 'n': 10, 'lookback': 378, 'q': 0.75, 'trend': 80, 'freq': 'W'}
    overlays = ['crash_vol', 'market_trend']
