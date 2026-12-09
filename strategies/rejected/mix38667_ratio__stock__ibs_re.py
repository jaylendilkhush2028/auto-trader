"""Backlog idea #38667 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ratio_xli_xlu_50_qld_shy; sp2_stock_bond_corr_regime_32897; sp1_ibs_reversion_19404.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38667
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ratio_xli_xlu_50_qld_shy; sp2_stock_bond_corr_regime_32897; sp1_ibs_reversion_19404."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QLD", "SHY", "SPY", "IEF", "SMH", "TQQQ"]
    trade_symbols = ["QLD", "SHY", "SPY", "IEF", "SMH", "TQQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QLD', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'IEF', 'trend': 300, 'n': 50}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
