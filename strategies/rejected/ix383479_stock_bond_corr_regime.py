"""Backlog idea #383479 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: trend 180 -> 108.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 383479
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: trend 180 -> 108."
    source = "Sprint 14 variation of tested idea lap_549768c68931_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "DIA", "TQQQ"]
    trade_symbols = []
    params = {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 108}
    overlays = ['market_trend']
