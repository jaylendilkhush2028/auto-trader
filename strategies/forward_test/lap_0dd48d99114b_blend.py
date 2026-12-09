"""Backlog idea #29920 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: evo9512_g_sbcorr_xlk_tlt_21_200; evo9709_g_lead_hyg_40_qqq_ief; g_paa_growth_k3_p2_126; g_ibs_qqq_0p1_0p8_5_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29920
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: evo9512_g_sbcorr_xlk_tlt_21_200; evo9709_g_lead_hyg_40_qqq_ief; g_paa_growth_k3_p2_126; g_ibs_qqq_0p1_0p8_5_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "HYG", "QQQ", "IEF", "SMH", "XLY", "XLV", "IWM"]
    trade_symbols = ["XLK", "TLT", "QQQ", "IEF", "SMH", "XLY", "XLV", "IWM"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 60, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 3, 'protection': 2, 'n': 126}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
