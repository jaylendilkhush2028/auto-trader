"""Backlog idea #438183 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_band_tqqq_200_0p01; sp23_correlation_regime_432048; sp23_stock_bond_corr_regime_431717; sp23_seasonal_switch_432552.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438183
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_band_tqqq_200_0p01; sp23_correlation_regime_432048; sp23_stock_bond_corr_regime_431717; sp23_seasonal_switch_432552."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "SHY", "UPRO", "QLD", "QQQ"]
    trade_symbols = ["TQQQ", "UPRO", "IEF", "XLK", "TLT", "QLD", "QQQ"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.01}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 160, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'seasonal_switch', 'symbols': ['QQQ', 'IEF', 'SPY', 'TLT'], 'params': {'risky': ['QQQ'], 'safe': ['TLT'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
