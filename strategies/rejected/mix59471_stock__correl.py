"""Backlog idea #59471 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_33477; sp2_correlation_regime_35236.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59471
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_33477; sp2_correlation_regime_35236."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "QLD"]
    trade_symbols = ["TQQQ", "TLT", "QLD", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 8, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 10, 'lookback': 252, 'q': 0.7, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
