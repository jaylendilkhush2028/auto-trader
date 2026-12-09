"""Backlog idea #97130 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto53521_ibs_reversion; sp1_correlation_regime_28109; sp8_stock_bond_corr_regime_88875.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97130
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto53521_ibs_reversion; sp1_correlation_regime_28109; sp8_stock_bond_corr_regime_88875."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "QQQ", "SPY", "SSO", "TLT", "GLD", "SHY", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 504, 'q': 0.7, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'SPY', 'SSO', 'TLT', 'GLD', 'TQQQ', 'SHY', 'SMH'], 'params': {'eq': 'TQQQ', 'bond': 'GLD', 'n': 20, 'trend': 250}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
