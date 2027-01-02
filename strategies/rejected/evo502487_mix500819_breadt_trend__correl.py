"""Backlog idea #502487 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_breadth_industries_200_50_sso_ief; sp24_trend_and_vol_493952; auto486348_correlation_regime | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502487
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_breadth_industries_200_50_sso_ief; sp24_trend_and_vol_493952; auto486348_correlation_regime | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO", "IEF", "SPY", "XLK", "GLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "TQQQ"]
    trade_symbols = ["SSO", "IEF", "SPY", "XLK", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 200, 'n': 64, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'crash_vol'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = ['market_trend']
