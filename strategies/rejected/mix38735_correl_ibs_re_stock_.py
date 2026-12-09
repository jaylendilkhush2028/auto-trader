"""Backlog idea #38735 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_correlation_regime_29324; sp1_ibs_reversion_20229; sp2_stock_bond_corr_regime_32845.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38735
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_correlation_regime_29324; sp1_ibs_reversion_20229; sp2_stock_bond_corr_regime_32845."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "TLT", "TQQQ", "IEF"]
    trade_symbols = ["SMH", "TLT", "TQQQ", "XLK", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'TLT', 'n': 15, 'lookback': 126, 'q': 0.75, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.448}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF'], 'params': {'eq': 'XLK', 'bond': 'IEF', 'n': 5, 'trend': 150}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
