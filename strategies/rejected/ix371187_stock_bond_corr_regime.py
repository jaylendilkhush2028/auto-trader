"""Backlog idea #371187 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: n 6 -> 4.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371187
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: n 6 -> 4."
    source = "Sprint 14 variation of tested idea lap_b5ecbd9dae44_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "GLD", "TQQQ"]
    trade_symbols = []
    params = {'eq': 'TQQQ', 'bond': 'GLD', 'n': 4, 'trend': 300}
    overlays = []
