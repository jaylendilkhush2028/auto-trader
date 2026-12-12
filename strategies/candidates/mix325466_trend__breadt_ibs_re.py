"""Backlog idea #325466 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214369; g_breadth_industries_200_50_sso_shy; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325466
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214369; g_breadth_industries_200_50_sso_shy; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "SHY", "GLD", "TQQQ", "SSO", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = ["SPY", "QQQ", "SHY", "GLD", "TQQQ", "SSO"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD', 'TQQQ', 'SSO'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 198}, 'overlays': ['crash_vol', 'atr_size'], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
