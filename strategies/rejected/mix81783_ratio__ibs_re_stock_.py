"""Backlog idea #81783 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_eem_spy_50_tqqq_shy; sp1_ibs_reversion_21075; sp5_stock_bond_corr_regime_49828.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81783
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_eem_spy_50_tqqq_shy; sp1_ibs_reversion_21075; sp5_stock_bond_corr_regime_49828."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EEM", "SPY", "TQQQ", "SHY", "QLD", "XLK", "TLT", "XLY"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "XLK", "TLT", "XLY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'TQQQ', 'SHY'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'XLY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 160}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
