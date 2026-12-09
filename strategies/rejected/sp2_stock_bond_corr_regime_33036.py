"""Backlog idea #33036 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: trend 150 -> 188; XLK -> TQQQ; trend 188 -> 235.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 33036
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: trend 150 -> 188; XLK -> TQQQ; trend 188 -> 235."
    source = "Sprint 2 variation of tested idea lap_2dc7060e5364_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "TQQQ"]
    trade_symbols = []
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 13, 'trend': 235}
    overlays = []
