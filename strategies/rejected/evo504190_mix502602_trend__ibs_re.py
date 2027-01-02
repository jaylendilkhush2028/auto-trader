"""Backlog idea #504190 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp24_trend_and_vol_494432; sp10_ibs_reversion_115959 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 504190
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp24_trend_and_vol_494432; sp10_ibs_reversion_115959 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "QLD", "TQQQ"]
    trade_symbols = ["SPY", "XLK", "GLD", "QLD", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 200, 'n': 16, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['market_trend']
