"""Backlog idea #361123 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57239_correlation_regime; evo268742_sp14_stock_bond_corr_regime_166571; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 361123
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57239_correlation_regime; evo268742_sp14_stock_bond_corr_regime_166571; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TQQQ", "SHY", "QQQ", "TLT"]
    trade_symbols = ["TQQQ", "GLD", "QQQ", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'TQQQ', 'SPY'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 16, 'trend': 210}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['QQQ', 'TLT', 'TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
