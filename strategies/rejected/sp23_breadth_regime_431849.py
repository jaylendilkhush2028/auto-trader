"""Backlog idea #433603 (breadth_regime). Generated from research/backlog.jsonl.

breadth_regime | sprint 23 (volatility_regime) variation: SPY -> TQQQ; drop overlay crash_vol; TQQQ -> SSO.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433603
    family = "breadth_regime"
    description = "breadth_regime | sprint 23 (volatility_regime) variation: SPY -> TQQQ; drop overlay crash_vol; TQQQ -> SSO."
    source = "Sprint 23 variation of tested idea lap_9abfba51d90e_breadth_regime (rule: breadth_regime)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "GLD", "TQQQ", "SSO"]
    trade_symbols = ["SSO", "GLD"]
    params = {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['GLD']}
    overlays = ['market_trend']
