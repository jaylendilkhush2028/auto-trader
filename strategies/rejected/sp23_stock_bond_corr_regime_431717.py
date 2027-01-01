"""Backlog idea #433471 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 23 (volatility_regime) variation: n 5 -> 10; XLK -> QLD.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 433471
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 23 (volatility_regime) variation: n 5 -> 10; XLK -> QLD."
    source = "Sprint 23 variation of tested idea lap_e4204345ee35_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "QLD"]
    trade_symbols = []
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 10, 'trend': 200}
    overlays = ['market_trend']
