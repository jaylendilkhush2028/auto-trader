"""Backlog idea #53364 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp2_correlation_regime_35537; sp5_stock_bond_corr_regime_49898; sp1_ibs_reversion_20730.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53364
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp2_correlation_regime_35537; sp5_stock_bond_corr_regime_49898; sp1_ibs_reversion_20730."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "TLT", "SPY", "GLD", "SSO", "IEF", "TQQQ", "QLD"]
    trade_symbols = ["XLK", "TQQQ", "TLT", "QLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'cash', 'n': 10, 'lookback': 756, 'q': 0.7, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'GLD', 'SSO', 'IEF', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 6, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.21, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
