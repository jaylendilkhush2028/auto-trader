"""Backlog idea #433832 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 23 (correlation_regime) variation: IEF -> SHY; SPY -> QLD; lookback 176 -> 352.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433832
    family = "correlation_regime"
    description = "correlation_regime | sprint 23 (correlation_regime) variation: IEF -> SHY; SPY -> QLD; lookback 176 -> 352."
    source = "Sprint 23 variation of tested idea lap_e1a5119b10c3_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "SHY", "QLD"]
    trade_symbols = ["QLD", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 10, 'lookback': 352, 'q': 0.9, 'trend': 144, 'freq': 'D'}
    overlays = []
