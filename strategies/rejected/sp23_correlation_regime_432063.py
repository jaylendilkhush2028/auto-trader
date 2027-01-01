"""Backlog idea #433817 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 23 (correlation_regime) variation: add overlay crash_vol; QQQ -> SSO; SSO -> UPRO.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433817
    family = "correlation_regime"
    description = "correlation_regime | sprint 23 (correlation_regime) variation: add overlay crash_vol; QQQ -> SSO; SSO -> UPRO."
    source = "Sprint 23 variation of tested idea lap_b911a33b0c0e_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SPY", "SSO", "UPRO"]
    trade_symbols = ["UPRO"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 10, 'lookback': 403, 'q': 0.7, 'trend': 150, 'freq': 'D'}
    overlays = ['crash_vol']
