"""Backlog idea #371170 (breadth_regime). Generated from research/backlog.jsonl.

breadth_regime | slight adjustment: threshold 0.5 -> 0.4.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371170
    family = "breadth_regime"
    description = "breadth_regime | slight adjustment: threshold 0.5 -> 0.4."
    source = "Sprint 2 variation of tested idea lap_9abfba51d90e_breadth_regime (rule: breadth_regime)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "GLD", "QLD"]
    trade_symbols = ["QLD", "GLD"]
    params = {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.4, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = ['market_trend']
