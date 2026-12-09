"""Backlog idea #83562 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto14056_ibs_reversion; sp5_stock_bond_corr_regime_49828.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83562
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto14056_ibs_reversion; sp5_stock_bond_corr_regime_49828."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "TLT", "XLY"]
    trade_symbols = ["TQQQ", "XLK", "TLT", "XLY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'XLY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 160}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
