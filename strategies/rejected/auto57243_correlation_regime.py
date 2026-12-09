"""Backlog idea #57243 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | variation: lookback 504 -> 252; add overlay market_trend; drop overlay market_trend.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57243
    family = "correlation_regime"
    description = "correlation_regime | variation: lookback 504 -> 252; add overlay market_trend; drop overlay market_trend."
    source = "Sprint 2 variation of tested idea lap_93208931bcbe_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 252, 'q': 0.99, 'trend': 0, 'freq': 'D'}
    overlays = []
