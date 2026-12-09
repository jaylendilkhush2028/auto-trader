"""Backlog idea #87097 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_20831; sp2_stock_bond_corr_regime_34172.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87097
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_20831; sp2_stock_bond_corr_regime_34172."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "TLT", "QQQ"]
    trade_symbols = ["TQQQ", "XLK", "TLT", "QQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'QQQ', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 10, 'trend': 188}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
