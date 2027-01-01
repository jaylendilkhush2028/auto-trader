"""Backlog idea #371116 (stock_bond_corr_regime). Generated from research/backlog.jsonl.

stock_bond_corr_regime | slight adjustment: n default -> 38.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371116
    family = "stock_bond_corr_regime"
    description = "stock_bond_corr_regime | slight adjustment: n default -> 38."
    source = "Sprint 8 variation of tested idea lap_afeebe790f5b_stock_bond_corr_regime (rule: stock_bond_corr_regime)"
    symbols = ["SPY", "IEF", "SMH", "SHY"]
    trade_symbols = []
    params = {'eq': 'SMH', 'bond': 'SHY', 'trend': 300, 'n': 38}
    overlays = ['crash_vol']
