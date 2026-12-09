"""Backlog idea #39582 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_32737; sp1_correlation_regime_27728.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39582
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_32737; sp1_correlation_regime_27728."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "IEF"]
    trade_symbols = ["TQQQ", "TLT", "UPRO", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 160}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 15, 'lookback': 252, 'q': 0.85, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': True}
    overlays = []
