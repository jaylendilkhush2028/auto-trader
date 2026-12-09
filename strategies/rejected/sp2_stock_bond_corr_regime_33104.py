"""Backlog idea #33104 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: XLK -> QLD; trend 150 -> 225.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 33104
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: XLK -> QLD; trend 150 -> 225."
    source = "Sprint 2 variation of tested idea lap_ff9de93a9fe8_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "IEF", "QLD"]
    trade_symbols = []
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 5, 'trend': 225}
    overlays = []
