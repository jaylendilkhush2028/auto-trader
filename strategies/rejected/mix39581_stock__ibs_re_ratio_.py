"""Backlog idea #39581 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32963; sp1_ibs_reversion_21023; sp1_ratio_regime_23014.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39581
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32963; sp1_ibs_reversion_21023; sp1_ratio_regime_23014."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "SMH", "GLD", "XLI", "XLU", "IEF", "TQQQ"]
    trade_symbols = ["SMH", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SMH', 'GLD'], 'params': {'eq': 'SMH', 'bond': 'GLD', 'n': 21, 'trend': 150}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.105, 'exit': 0.99, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 120, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
