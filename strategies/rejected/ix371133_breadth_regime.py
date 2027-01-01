"""Backlog idea #371133 (breadth_regime). Generated from research/backlog.jsonl.

breadth_regime | slight adjustment: n 600 -> 480.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371133
    family = "breadth_regime"
    description = "breadth_regime | slight adjustment: n 600 -> 480."
    source = "Sprint 8 variation of tested idea lap_9abfba51d90e_breadth_regime (rule: breadth_regime)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "GLD"]
    trade_symbols = ["SPY", "GLD"]
    params = {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 480, 'threshold': 0.35, 'risk_on': ['SPY'], 'risk_off': ['GLD']}
    overlays = ['market_trend', 'crash_vol']
