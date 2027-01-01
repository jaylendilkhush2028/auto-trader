"""Backlog idea #428264 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix367723_amihud_regime; g_breadth_industries_200_50_upro_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428264
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix367723_amihud_regime; g_breadth_industries_200_50_upro_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "QQQ", "SHY", "IEF", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO"]
    trade_symbols = ["QQQ", "SHY", "UPRO"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['DIA', 'QQQ', 'SHY', 'IEF'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 504, 'q': 0.99, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 1}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': False}
    overlays = []
