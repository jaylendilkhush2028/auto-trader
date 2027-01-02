"""Backlog idea #504204 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp24_trend_and_vol_494230; auto490096_ibs_reversion | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 504204
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp24_trend_and_vol_494230; auto490096_ibs_reversion | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "TQQQ"]
    trade_symbols = ["SPY", "XLK", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 105, 'n': 30, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
