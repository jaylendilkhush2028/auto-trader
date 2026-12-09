"""Backlog idea #57037 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix47205_ibs_reversion; sp5_correlation_regime_50478; sp2_stock_bond_corr_regime_33585; sp1_ratio_regime_22586.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57037
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix47205_ibs_reversion; sp5_correlation_regime_50478; sp2_stock_bond_corr_regime_33585; sp1_ratio_regime_22586."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TLT", "SMH", "QQQ", "UPRO"]
    trade_symbols = ["TQQQ", "SHY", "TLT", "UPRO"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.281, 'exit': 0.7, 'max_hold': 25, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 13, 'lookback': 32, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 26, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'SHY', 'UPRO'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 52, 'risk_on': ['UPRO'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}], 'risk_parity': True}
    overlays = []
