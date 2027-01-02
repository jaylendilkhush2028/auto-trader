"""Backlog idea #502493 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto486348_correlation_regime; ix478282_amihud_regime; sp24_trend_and_vol_493903 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502493
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto486348_correlation_regime; ix478282_amihud_regime; sp24_trend_and_vol_493903 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "GLD", "SPY", "IWM"]
    trade_symbols = ["TQQQ", "GLD", "SPY", "QQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 29, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 30, 'freq': 'W', 'fast': 2}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 225, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
