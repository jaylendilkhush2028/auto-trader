"""Backlog idea #87111 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57223_stock_bond_corr_regime; sp6_amihud_regime_66997; g_band_tqqq_200_0p01.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87111
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57223_stock_bond_corr_regime; sp6_amihud_regime_66997; g_band_tqqq_200_0p01."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "TQQQ", "IWM", "SMH", "GLD", "UPRO"]
    trade_symbols = ["TQQQ", "TLT", "UPRO", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 160}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 25, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 300, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.01}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
