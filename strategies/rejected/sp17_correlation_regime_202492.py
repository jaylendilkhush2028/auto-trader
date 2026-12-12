"""Backlog idea #204069 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 17 (correlation_regime) variation: IEF -> TLT; TLT -> SHY; SPY -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 204069
    family = "correlation_regime"
    description = "correlation_regime | sprint 17 (correlation_regime) variation: IEF -> TLT; TLT -> SHY; SPY -> TQQQ."
    source = "Sprint 17 variation of tested idea lap_bc57b58293d9_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SPY", "TLT", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}
    overlays = []
