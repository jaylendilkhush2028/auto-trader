"""Backlog idea #38694 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32596; sp1_correlation_regime_28033; sp1_ibs_reversion_20211.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38694
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32596; sp1_correlation_regime_28033; sp1_ibs_reversion_20211."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SPY", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "QLD"]
    trade_symbols = ["SMH", "TLT", "QQQ", "GLD", "QLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 42, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 504, 'q': 0.75, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'max_hold': 6}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
