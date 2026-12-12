"""Backlog idea #325357 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp18_sma_switch_213967; sp18_trend_and_vol_214262.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325357
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp18_sma_switch_213967; sp18_trend_and_vol_214262."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "QQQ", "SHY", "XLY"]
    trade_symbols = ["QQQ", "GLD", "SPY", "SHY", "XLY"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['SPY', 'XLK', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'n': 225, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'SHY', 'GLD', 'XLY'], 'params': {'on': 'SPY', 'risk_on': ['XLY'], 'risk_off': ['GLD'], 'trend': 300, 'n': 25}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
