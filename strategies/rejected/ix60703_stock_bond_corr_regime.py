"""Backlog idea #60703 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: n 5 -> 6.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 60703
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: n 5 -> 6."
    source = "Sprint 2 variation of tested idea lap_a9d3816e95d1_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SPY", "TQQQ"]
    trade_symbols = []
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 6, 'trend': 225}
    overlays = []
