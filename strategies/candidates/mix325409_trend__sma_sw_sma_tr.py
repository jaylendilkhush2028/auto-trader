"""Backlog idea #325409 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214389; sp18_sma_switch_213822; sp18_sma_trend_214000.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325409
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214389; sp18_sma_switch_213822; sp18_sma_trend_214000."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "UPRO", "XLK", "SMH"]
    trade_symbols = ["SPY", "QQQ", "GLD", "XLK", "SMH"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 96, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY', 'UPRO', 'XLK'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'sma_trend', 'symbols': ['SMH'], 'params': {'n': 158, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
