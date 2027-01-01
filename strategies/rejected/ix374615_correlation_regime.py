"""Backlog idea #374615 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + market trend exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374615
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + market trend exit."
    source = "Sprint 8 variation of tested idea lap_c05c749c84c0_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SPY"]
    trade_symbols = ["SPY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'cash', 'n': 16, 'lookback': 504, 'q': 0.85, 'trend': 100, 'freq': 'D'}
    overlays = ['market_trend']
