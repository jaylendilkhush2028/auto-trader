"""Backlog idea #97174 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp5_correlation_regime_50218; sp8_stock_bond_corr_regime_88891; sp4_ibs_reversion_43568.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97174
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp5_correlation_regime_50218; sp8_stock_bond_corr_regime_88891; sp4_ibs_reversion_43568."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TQQQ", "QQQ", "TLT", "SSO", "UPRO"]
    trade_symbols = ["TQQQ", "GLD", "SSO", "TLT", "UPRO"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO'], 'params': {'eq': 'SSO', 'bond': 'TLT', 'n': 5, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
