"""Backlog idea #16727 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: evo9346_g_sbcorr_qqq_tlt_63_100; g_ratio_xli_xlu_50_qqq_ief; evo9545_g_ibs_qqq_0p1_0p8_10_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 16727
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: evo9346_g_sbcorr_qqq_tlt_63_100; g_ratio_xli_xlu_50_qqq_ief; evo9545_g_ibs_qqq_0p1_0p8_10_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "XLI", "XLU", "IEF"]
    trade_symbols = ["QQQ", "TLT", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 63, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
