"""Backlog idea #32663 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: trend 160 -> 112; XLK -> QLD.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32663
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: trend 160 -> 112; XLK -> QLD."
    source = "Sprint 2 variation of tested idea lap_853f1173fc0f_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "QLD"]
    trade_symbols = []
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 10, 'trend': 112}
    overlays = []
