"""Backlog idea #325385 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp18_trend_and_vol_214411; g_breadth_industries_200_50_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325385
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp18_trend_and_vol_214411; g_breadth_industries_200_50_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "IEF", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QLD", "SHY"]
    trade_symbols = ["SPY", "XLK", "GLD", "IEF", "QLD", "SHY"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'IEF'], 'params': {'on': 'SPY', 'trend': 100, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
