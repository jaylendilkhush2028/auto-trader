"""Backlog idea #204364 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 17 (correlation_regime) variation: IEF -> TLT; SPY -> TQQQ; TLT -> SHY.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 204364
    family = "correlation_regime"
    description = "correlation_regime | sprint 17 (correlation_regime) variation: IEF -> TLT; SPY -> TQQQ; TLT -> SHY."
    source = "Sprint 17 variation of tested idea lap_9069e7060170_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 200, 'freq': 'W'}
    overlays = []
