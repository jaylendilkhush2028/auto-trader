"""Backlog idea #433870 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 23 (correlation_regime) variation: drop overlay vol_target; XLK -> QLD; trend 80 -> 160.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433870
    family = "correlation_regime"
    description = "correlation_regime | sprint 23 (correlation_regime) variation: drop overlay vol_target; XLK -> QLD; trend 80 -> 160."
    source = "Sprint 23 variation of tested idea lap_4c94f66230f6_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "QLD"]
    trade_symbols = ["QLD", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 12, 'lookback': 605, 'q': 0.8, 'trend': 160, 'freq': 'W'}
    overlays = []
