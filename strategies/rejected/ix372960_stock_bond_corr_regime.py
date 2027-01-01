"""Backlog idea #372960 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 150 -> 120.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372960
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 150 -> 120."
    source = "Sprint 17 variation of tested idea lap_fdf53178ebdc_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "IEF", "SHY"]
    trade_symbols = []
    params = {'eq': 'XLK', 'bond': 'SHY', 'n': 8, 'trend': 120}
    overlays = []
