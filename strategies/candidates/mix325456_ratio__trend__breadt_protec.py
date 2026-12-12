"""Backlog idea #325456 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ratio_xhb_spy_200_tqqq_ief; sp18_trend_and_vol_214339; g_breadth_industries_200_50_sso_ief; sp18_protective_aa_214222.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325456
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ratio_xhb_spy_200_tqqq_ief; sp18_trend_and_vol_214339; g_breadth_industries_200_50_sso_ief; sp18_protective_aa_214222."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "TQQQ", "IEF", "QQQ", "GLD", "SMH", "XBI", "KRE", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO", "XLK", "XLY", "XLV", "IWM"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "GLD", "SSO", "XLK", "SMH", "XLY", "XLV", "IWM"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 30, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 8, 'protection': 2, 'n': 252}, 'overlays': [], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF']}], 'risk_parity': False}
    overlays = []
