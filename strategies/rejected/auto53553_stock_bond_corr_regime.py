"""Backlog idea #53553 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | variation: XLK -> TQQQ.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53553
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | variation: XLK -> TQQQ."
    source = "Sprint 2 variation of tested idea lap_1e16d10b0311_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "TQQQ"]
    trade_symbols = []
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 180}
    overlays = []
