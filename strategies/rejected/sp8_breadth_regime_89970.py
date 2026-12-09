"""Backlog idea #91760 (breadth_regime). Generated from research/backlog.jsonl.

breadth_regime | sprint 8 (volatility_regime) variation: XLK -> DIA; DIA -> TQQQ; IEF -> GLD.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 91760
    family = "breadth_regime"
    description = "breadth_regime | sprint 8 (volatility_regime) variation: XLK -> DIA; DIA -> TQQQ; IEF -> GLD."
    source = "Sprint 8 variation of tested idea lap_59d9d0eb832c_breadth_regime (rule: breadth_regime)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "XLK", "DIA", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100, 'threshold': 0.4, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol']
