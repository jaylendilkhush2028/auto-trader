"""Backlog idea #97107 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_19404; sp8_stock_bond_corr_regime_88713.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97107
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_19404; sp8_stock_bond_corr_regime_88713."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "TLT", "XLK"]
    trade_symbols = ["TQQQ", "QQQ", "TLT", "XLK"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 75}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
