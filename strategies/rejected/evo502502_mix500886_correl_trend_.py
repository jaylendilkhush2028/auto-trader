"""Backlog idea #502502 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto486348_correlation_regime; sp24_trend_and_vol_493789 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502502
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto486348_correlation_regime; sp24_trend_and_vol_493789 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "GLD", "SPY", "QLD", "IWM"]
    trade_symbols = ["TQQQ", "GLD", "SPY", "QLD", "IWM"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'QLD', 'IWM'], 'params': {'on': 'SPY', 'trend': 100, 'n': 30, 'risk_on': ['IWM'], 'risk_off': ['GLD'], 'long_n': 151}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['market_trend']
