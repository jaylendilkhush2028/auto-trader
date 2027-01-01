"""Backlog idea #429926 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix363984_trend_and_vol; sp19_ibs_reversion_221085 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 429926
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix363984_trend_and_vol; sp19_ibs_reversion_221085 | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "SSO", "QQQ", "TQQQ"]
    trade_symbols = ["SPY", "XLK", "GLD", "SSO", "QQQ", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'SSO', 'QQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 315}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol', 'market_trend']
