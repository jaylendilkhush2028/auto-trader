"""Backlog idea #325358 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_breadth_industries_200_50_sso_ief; sp18_trend_and_vol_214202; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325358
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_breadth_industries_200_50_sso_ief; sp18_trend_and_vol_214202; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO", "IEF", "SPY", "QQQ", "SHY", "GLD", "DIA", "TQQQ"]
    trade_symbols = ["SSO", "IEF", "SPY", "QQQ", "SHY", "GLD", "DIA", "TQQQ"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD', 'DIA'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 504}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
