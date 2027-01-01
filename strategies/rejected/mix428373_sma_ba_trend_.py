"""Backlog idea #428373 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_band_tqqq_200_0p03; ix369347_trend_and_vol.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428373
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_band_tqqq_200_0p03; ix369347_trend_and_vol."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "SHY", "GLD", "UPRO"]
    trade_symbols = ["TQQQ", "SPY", "SHY", "GLD", "UPRO"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.03}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'SHY', 'GLD', 'UPRO'], 'params': {'on': 'SPY', 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'trend': 300, 'n': 20, 'long_n': 202}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
