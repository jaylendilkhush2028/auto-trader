"""Backlog idea #325374 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp18_sma_switch_214012; g_breadth_industries_200_50_qld_ief; sp18_trend_and_vol_214257.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325374
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp18_sma_switch_214012; g_breadth_industries_200_50_qld_ief; sp18_trend_and_vol_214257."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "GLD", "QQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QLD", "IEF"]
    trade_symbols = ["QQQ", "GLD", "QLD", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD', 'IEF'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': ['atr_size'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
