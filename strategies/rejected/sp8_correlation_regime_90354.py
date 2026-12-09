"""Backlog idea #92144 (correlation_regime). Generated from research/backlog.jsonl.

correlation_regime | sprint 8 (correlation_regime) variation: lookback 126 -> 252; SPY -> QLD; QLD -> TQQQ.
Why it might work: a nearby setting of a correlation regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 92144
    family = "correlation_regime"
    description = "correlation_regime | sprint 8 (correlation_regime) variation: lookback 126 -> 252; SPY -> QLD; QLD -> TQQQ."
    source = "Sprint 8 variation of tested idea lap_9069e7060170_correlation_regime (rule: correlation_regime)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "SHY", "QLD", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 10, 'lookback': 252, 'q': 0.75, 'trend': 200, 'freq': 'W'}
    overlays = []
