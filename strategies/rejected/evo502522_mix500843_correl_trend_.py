"""Backlog idea #502522 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix469364_correlation_regime; sp24_trend_and_vol_493878 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502522
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix469364_correlation_regime; sp24_trend_and_vol_493878 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "GLD", "TQQQ", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "SPY", "XLK", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 13, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'SHY'], 'params': {'on': 'SPY', 'trend': 100, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend']
