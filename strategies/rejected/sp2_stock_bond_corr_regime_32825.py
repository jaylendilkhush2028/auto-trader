"""Backlog idea #32825 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 6 -> 12; drop overlay crash_vol.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32825
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | sprint 2 (volatility_regime) variation: n 6 -> 12; drop overlay crash_vol."
    source = "Sprint 2 variation of tested idea lap_8bb224d009fa_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SPY", "QLD"]
    trade_symbols = ["QLD", "TLT"]
    params = {'eq': 'QLD', 'bond': 'TLT', 'n': 12, 'trend': 150}
    overlays = []
