"""Backlog idea #29913 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: evo9728_g_lead_hyg_40_qqq_shy; g_ratio_xli_xlu_50_qqq_ief; evo9805_evo9438_evo9315_g_sbcorr_qqq_tlt_21_200; g_ibs_qqq_0p2_0p8_5_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29913
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: evo9728_g_lead_hyg_40_qqq_shy; g_ratio_xli_xlu_50_qqq_ief; evo9805_evo9438_evo9315_g_sbcorr_qqq_tlt_21_200; g_ibs_qqq_0p2_0p8_5_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "XLI", "XLU", "IEF", "TLT"]
    trade_symbols = ["QQQ", "SHY", "IEF", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 22, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
