"""Backlog idea #438256 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431824; sp23_seasonal_switch_432513; sp23_correlation_regime_432048.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438256
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431824; sp23_seasonal_switch_432513; sp23_correlation_regime_432048."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "GLD", "SMH", "TQQQ", "XLK", "IEF", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "UPRO"]
    trade_symbols = ["TQQQ", "TLT", "QQQ", "XLK", "IEF", "UPRO"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'GLD', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 420}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'seasonal_switch', 'symbols': ['QQQ', 'XLK', 'IEF', 'SPY', 'GLD'], 'params': {'risky': ['QQQ', 'XLK'], 'safe': ['IEF'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': [], 'trade_symbols': ['QQQ', 'XLK', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 160, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
