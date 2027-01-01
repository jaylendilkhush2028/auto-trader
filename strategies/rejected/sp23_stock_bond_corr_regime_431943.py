"""Backlog idea #433697 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 23 (volatility_regime) variation: trend 150 -> 225; IEF -> TLT; XLK -> TQQQ.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433697
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 23 (volatility_regime) variation: trend 150 -> 225; IEF -> TLT; XLK -> TQQQ."
    source = "Sprint 23 variation of tested idea lap_fdf53178ebdc_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "IEF", "TQQQ"]
    trade_symbols = []
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 6, 'trend': 225}
    overlays = []
