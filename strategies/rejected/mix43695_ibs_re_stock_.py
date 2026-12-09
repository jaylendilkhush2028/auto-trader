"""Backlog idea #43695 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_18635; sp2_stock_bond_corr_regime_33006.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43695
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_18635; sp2_stock_bond_corr_regime_33006."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "QQQ", "IEF", "SPY", "TLT"]
    trade_symbols = ["QLD", "QQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.188, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TLT'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 8, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'QLD']}], 'risk_parity': False}
    overlays = []
