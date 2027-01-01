"""Backlog idea #372968 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: trend 144 -> 180; + atr filter exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372968
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: trend 144 -> 180; + atr filter exit."
    source = "Sprint 11 variation of tested idea lap_e1a5119b10c3_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "SHY", "SMH"]
    trade_symbols = ["SMH", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 10, 'lookback': 176, 'q': 0.9, 'trend': 180, 'freq': 'D'}
    overlays = ['atr_filter']
