"""Backlog idea #32702 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: XLK -> UPRO.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32702
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: XLK -> UPRO."
    source = "Sprint 2 variation of tested idea lap_b5ecbd9dae44_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "UPRO"]
    trade_symbols = []
    params = {'eq': 'UPRO', 'bond': 'TLT', 'n': 6, 'trend': 150}
    overlays = []
