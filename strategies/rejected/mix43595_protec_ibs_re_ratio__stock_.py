"""Backlog idea #43595 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp3_protective_aa_42004; sp1_ibs_reversion_19318; g_ratio_xli_xlu_50_upro_ief; auto13826_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43595
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp3_protective_aa_42004; sp1_ibs_reversion_19318; g_ratio_xli_xlu_50_upro_ief; auto13826_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY", "QLD", "XLI", "XLU", "UPRO"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "QLD", "UPRO"]
    params = {'parts': [{'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 4, 'protection': 1, 'n': 176}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'UPRO', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'IEF', 'n': 15, 'trend': 300}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
