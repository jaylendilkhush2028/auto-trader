"""Backlog idea #374680 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: n 12 -> 10.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374680
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: n 12 -> 10."
    source = "Sprint 2 variation of tested idea lap_8bb224d009fa_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["XLK", "TLT", "SPY", "QLD", "UPRO"]
    trade_symbols = ["UPRO", "TLT"]
    params = {'eq': 'UPRO', 'bond': 'TLT', 'n': 10, 'trend': 150}
    overlays = ['crash_vol']
