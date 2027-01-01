"""Backlog idea #434723 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_lead_xlu_63_tqqq_ief; g_ratio_xrt_xlp_50_sso_ief; sp23_stock_bond_corr_regime_431934; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434723
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_lead_xlu_63_tqqq_ief; g_ratio_xrt_xlp_50_sso_ief; sp23_stock_bond_corr_regime_431934; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLU", "TQQQ", "IEF", "XRT", "XLP", "SSO", "QQQ", "TLT", "XLY"]
    trade_symbols = ["TQQQ", "IEF", "SSO", "QQQ", "TLT", "XLY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'TQQQ', 'IEF'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'SSO', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLY', 'SSO'], 'params': {'eq': 'SSO', 'bond': 'TLT', 'n': 10, 'trend': 250}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
