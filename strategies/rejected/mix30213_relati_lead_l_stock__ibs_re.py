"""Backlog idea #30213 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_rs_qqq_gld_252; sp1_lead_lag_22808; evo9699_evo9463_evo9321_g_sbcorr_qqq_tlt_21_100; sp1_ibs_reversion_20530.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30213
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_rs_qqq_gld_252; sp1_lead_lag_22808; evo9699_evo9463_evo9321_g_sbcorr_qqq_tlt_21_100; sp1_ibs_reversion_20530."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "GLD", "LQD", "TLT", "IEF", "QLD", "XLK"]
    trade_symbols = ["QQQ", "GLD", "QLD", "IEF", "TLT", "XLK"]
    params = {'parts': [{'family': 'relative_strength_switch', 'symbols': ['QQQ', 'GLD'], 'params': {'a': 'QQQ', 'b': 'GLD', 'n': 252, 'freq': 'W', 'abs_filter': False}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'QLD'], 'params': {'leader': 'LQD', 'n': 189, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 8, 'trend': 100}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.16, 'exit': 0.84, 'max_hold': 20, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
