"""Backlog idea #39506 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto14274_stock_bond_corr_regime; c5_ov_scale_out_g_ibs_smh_0p1_0p7_10_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39506
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto14274_stock_bond_corr_regime; c5_ov_scale_out_g_ibs_smh_0p1_0p7_10_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "TQQQ", "SMH"]
    trade_symbols = ["QQQ", "IEF", "TQQQ", "SMH"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 5, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
