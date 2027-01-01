"""Backlog idea #376572 (breadth_regime). Generated from research/backlog.jsonl.

breadth_regime | slight adjustment: + atr filter exit.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376572
    family = "breadth_regime"
    description = "breadth_regime | slight adjustment: + atr filter exit."
    source = "Sprint 8 variation of tested idea lap_59d9d0eb832c_breadth_regime (rule: breadth_regime)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "XLK", "QLD"]
    trade_symbols = ["QLD", "IEF"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 125, 'threshold': 0.4, 'risk_on': ['QLD'], 'risk_off': ['IEF']}
    overlays = ['crash_vol', 'atr_filter']
