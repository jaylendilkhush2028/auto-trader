"""Backlog idea #374638 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + atr filter exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374638
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + atr filter exit."
    source = "Sprint 20 variation of tested idea lap_9069e7060170_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "SHY", "QLD"]
    trade_symbols = ["QLD", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 200, 'freq': 'W'}
    overlays = ['atr_filter']
