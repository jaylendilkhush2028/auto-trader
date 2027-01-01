"""Backlog idea #428248 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_breadth_industries_200_50_sso_shy; ix369302_stock_bond_corr_regime; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428248
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_breadth_industries_200_50_sso_shy; ix369302_stock_bond_corr_regime; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO", "SHY", "QQQ", "TLT", "SPY", "GLD", "TQQQ"]
    trade_symbols = ["SSO", "SHY", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'GLD'], 'params': {'eq': 'SSO', 'bond': 'TLT', 'n': 21, 'trend': 120}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
