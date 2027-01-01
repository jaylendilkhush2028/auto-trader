"""Backlog idea #428304 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix367710_sma_switch; g_ratio_xhb_spy_50_upro_shy; g_breadth_industries_200_50_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428304
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix367710_sma_switch; g_ratio_xhb_spy_50_upro_shy; g_breadth_industries_200_50_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "IEF", "GLD", "SHY", "TQQQ", "XHB", "UPRO", "SMH", "XBI", "KRE", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO"]
    trade_symbols = ["TQQQ", "SHY", "UPRO", "SSO", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'GLD', 'SHY', 'TQQQ'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['scale_out'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'UPRO', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
