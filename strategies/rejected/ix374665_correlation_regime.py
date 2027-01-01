"""Backlog idea #374665 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | slight adjustment: + crash vol exit.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374665
    family = "correlation_regime"
    description = "correlation_regime | slight adjustment: + crash vol exit."
    source = "Sprint 11 variation of tested idea lap_f84f314e886b_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "GLD", "IEF", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 10, 'lookback': 403, 'q': 0.85, 'trend': 100, 'freq': 'D'}
    overlays = ['crash_vol']
