"""Backlog idea #38789 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32718; sp1_ibs_reversion_18522; sp1_correlation_regime_27815.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38789
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32718; sp1_ibs_reversion_18522; sp1_correlation_regime_27815."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "TQQQ", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF"]
    trade_symbols = ["QQQ", "TLT", "TQQQ", "XLK", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 5, 'trend': 256}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.1, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': False}
    overlays = []
