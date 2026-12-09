"""Backlog idea #30153 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_wf_model_25477; sp1_ibs_reversion_18717; evo9336_g_sbcorr_qqq_ief_21_200; g_breadth_industries_100_50_xlk_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30153
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_wf_model_25477; sp1_ibs_reversion_18717; evo9336_g_sbcorr_qqq_ief_21_200; g_breadth_industries_100_50_xlk_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "IEF", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = ["QQQ", "XLK", "IEF"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['QQQ'], 'params': {'model': 'lasso', 'thr': 0.44}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.438, 'max_hold': 20, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 21, 'trend': 300}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'XLK', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 100, 'threshold': 0.5, 'risk_on': ['XLK'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': True}
    overlays = []
