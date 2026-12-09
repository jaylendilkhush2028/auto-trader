"""Backlog idea #55299 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_20667; sp2_stock_bond_corr_regime_34172.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55299
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_20667; sp2_stock_bond_corr_regime_34172."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "TLT", "QQQ", "TQQQ"]
    trade_symbols = ["QLD", "XLK", "TLT", "QQQ", "TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 24, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'QQQ', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 10, 'trend': 188}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
