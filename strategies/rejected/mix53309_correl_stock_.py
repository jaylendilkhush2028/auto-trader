"""Backlog idea #53309 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_correlation_regime_29395; sp2_stock_bond_corr_regime_34176.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53309
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_correlation_regime_29395; sp2_stock_bond_corr_regime_34176."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "IEF", "TLT", "SPY", "QLD"]
    trade_symbols = ["UPRO", "IEF", "QLD", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'lookback': 504, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'UPRO', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 5, 'trend': 100}, 'overlays': [], 'trade_symbols': ['QLD', 'TLT']}], 'risk_parity': True}
    overlays = []
