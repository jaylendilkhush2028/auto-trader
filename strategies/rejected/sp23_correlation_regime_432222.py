"""Backlog idea #433976 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 23 (correlation_regime) variation: SPY -> QLD; SHY -> TLT; trend 188 -> 94.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433976
    family = "correlation_regime"
    description = "correlation_regime | sprint 23 (correlation_regime) variation: SPY -> QLD; SHY -> TLT; trend 188 -> 94."
    source = "Sprint 23 variation of tested idea lap_c6b3c74409cd_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "QLD", "TLT"]
    trade_symbols = ["QLD", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'TLT', 'n': 8, 'lookback': 199, 'q': 0.99, 'trend': 94, 'freq': 'D'}
    overlays = ['crash_vol']
