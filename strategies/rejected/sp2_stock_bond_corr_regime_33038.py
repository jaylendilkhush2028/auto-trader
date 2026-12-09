"""Backlog idea #33038 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: XLK -> SMH; n 10 -> 5.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 33038
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: XLK -> SMH; n 10 -> 5."
    source = "Sprint 2 variation of tested idea lap_853f1173fc0f_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SMH"]
    trade_symbols = []
    params = {'eq': 'SMH', 'bond': 'TLT', 'n': 5, 'trend': 160}
    overlays = []
