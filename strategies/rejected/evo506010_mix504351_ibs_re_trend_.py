"""Backlog idea #506010 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix432901_ibs_reversion; sp24_trend_and_vol_494831 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 506010
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix432901_ibs_reversion; sp24_trend_and_vol_494831 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "QQQ", "GLD", "QLD"]
    trade_symbols = ["TQQQ", "SPY", "QQQ", "GLD", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.105, 'exit': 0.99, 'max_hold': 13, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 36, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['market_trend']
