"""Backlog idea #53427 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | variation: drop overlay crash_vol; SPY -> QLD.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53427
    family = "correlation_regime"
    description = "correlation_regime | variation: drop overlay crash_vol; SPY -> QLD."
    source = "Sprint 2 variation of tested idea lap_0c204b27dae9_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QLD"]
    trade_symbols = ["QLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 13, 'lookback': 756, 'q': 0.8, 'trend': 0, 'freq': 'D'}
    overlays = []
