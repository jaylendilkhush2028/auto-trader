"""Backlog idea #93163 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: lookback 630 -> 315; SPY -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 93163
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: lookback 630 -> 315; SPY -> TQQQ."
    source = "Sprint 8 variation of tested idea lap_61b79d01837e_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "TLT", "SPY", "SHY", "GLD", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 21, 'lookback': 315, 'q': 0.99, 'trend': 100, 'freq': 'D'}
    overlays = ['crash_vol']
