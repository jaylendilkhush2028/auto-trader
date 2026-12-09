"""Backlog idea #33082 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 4 -> 3; XLK -> QLD.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 33082
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 4 -> 3; XLK -> QLD."
    source = "Sprint 2 variation of tested idea lap_1bd19ce3ede1_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "QLD"]
    trade_symbols = []
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 3, 'trend': 200}
    overlays = []
