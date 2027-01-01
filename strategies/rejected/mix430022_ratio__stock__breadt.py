"""Backlog idea #430022 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xhb_spy_200_sso_shy; ix372960_stock_bond_corr_regime; g_breadth_industries_200_50_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430022
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xhb_spy_200_sso_shy; ix372960_stock_bond_corr_regime; g_breadth_industries_200_50_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "SSO", "SHY", "XLK", "TLT", "IEF", "SMH", "XBI", "KRE", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = ["SSO", "SHY", "XLK", "TLT", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'SHY'], 'params': {'eq': 'XLK', 'bond': 'SHY', 'n': 8, 'trend': 120}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
