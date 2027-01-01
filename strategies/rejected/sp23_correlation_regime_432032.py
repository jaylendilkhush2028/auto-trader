"""Backlog idea #433786 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 23 (correlation_regime) variation: XLK -> SPY; SPY -> SSO; SSO -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433786
    family = "correlation_regime"
    description = "correlation_regime | sprint 23 (correlation_regime) variation: XLK -> SPY; SPY -> SSO; SSO -> TQQQ."
    source = "Sprint 23 variation of tested idea lap_a08a586b0d1f_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY", "SSO", "TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 188, 'freq': 'D'}
    overlays = ['crash_vol']
