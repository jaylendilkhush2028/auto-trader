"""Backlog idea #325480 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp18_sma_switch_213850; sp18_trend_and_vol_214305.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325480
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp18_sma_switch_213850; sp18_trend_and_vol_214305."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "GLD", "QQQ", "XLK"]
    trade_symbols = ["QQQ", "GLD", "SPY", "XLK"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 10, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'long_n': 755}, 'overlays': ['atr_size'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
