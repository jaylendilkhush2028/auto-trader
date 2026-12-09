"""Backlog idea #98925 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57261_ibs_reversion; sp1_correlation_regime_28626; sp8_stock_bond_corr_regime_89239.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 98925
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57261_ibs_reversion; sp1_correlation_regime_28626; sp8_stock_bond_corr_regime_89239."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD", "QQQ", "TLT", "IEF", "SMH", "SPY"]
    trade_symbols = ["TQQQ", "GLD", "QQQ", "TLT", "XLK", "IEF", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.188, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 30, 'lookback': 126, 'q': 0.7, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK', 'IEF', 'SMH', 'SPY'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'XLK', 'IEF', 'SMH']}], 'risk_parity': False}
    overlays = []
