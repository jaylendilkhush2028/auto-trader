"""Backlog idea #325454 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp17_correlation_regime_202729; g_breadth_industries_200_50_upro_shy; sp18_trend_and_vol_214217.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325454
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp17_correlation_regime_202729; g_breadth_industries_200_50_upro_shy; sp18_trend_and_vol_214217."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY", "TQQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "SHY", "GLD", "SSO"]
    trade_symbols = ["TQQQ", "UPRO", "SHY", "SPY", "GLD", "SSO"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 225, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'SHY', 'GLD', 'SSO'], 'params': {'on': 'SPY', 'risk_on': ['SSO'], 'risk_off': ['GLD'], 'trend': 600, 'n': 25, 'long_n': 202}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
