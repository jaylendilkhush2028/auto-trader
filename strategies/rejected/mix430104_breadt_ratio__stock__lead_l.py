"""Backlog idea #430104 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_breadth_industries_200_50_qld_ief; g_ratio_xhb_spy_200_sso_ief; ix371187_stock_bond_corr_regime; ix371237_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430104
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_breadth_industries_200_50_qld_ief; g_ratio_xhb_spy_200_sso_ief; ix371187_stock_bond_corr_regime; ix371237_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QLD", "IEF", "SPY", "SSO", "XLK", "TLT", "GLD", "TQQQ", "HYG", "QQQ", "SHY", "IWM", "UPRO"]
    trade_symbols = ["QLD", "IEF", "SSO", "XLK", "TLT", "GLD", "TQQQ", "UPRO"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'GLD', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'GLD', 'n': 4, 'trend': 300}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'IEF', 'IWM', 'UPRO'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': True}
    overlays = []
