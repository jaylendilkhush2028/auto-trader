"""Backlog idea #325433 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp18_trend_and_vol_214211; sp18_sma_switch_213875; g_band_tqqq_200_0p03.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325433
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp18_trend_and_vol_214211; sp18_sma_switch_213875; g_band_tqqq_200_0p03."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "GLD", "QQQ", "IEF", "XLK", "SHY", "TQQQ"]
    trade_symbols = ["SPY", "GLD", "QQQ", "XLK", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'trend': 105, 'n': 25, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 315}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'SPY', 'IEF', 'XLK', 'SHY'], 'params': {'on': 'QQQ', 'n': 192, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.03}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
