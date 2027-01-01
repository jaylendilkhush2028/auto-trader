"""Backlog idea #430122 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix372869_protective_aa; ix372990_trend_and_vol; g_breadth_industries_200_50_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430122
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix372869_protective_aa; ix372990_trend_and_vol; g_breadth_industries_200_50_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY", "GLD", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "SHY"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SPY", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 5, 'protection': 2, 'n': 151}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 128, 'n': 32, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 315}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
