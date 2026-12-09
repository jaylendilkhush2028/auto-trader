"""Backlog idea #100638 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_19604; sp8_stock_bond_corr_regime_89398; auto57450_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100638
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_19604; sp8_stock_bond_corr_regime_89398; auto57450_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "TLT", "SPY", "SSO", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "IEF"]
    trade_symbols = ["TQQQ", "SSO", "TLT", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'GLD'], 'params': {'eq': 'SSO', 'bond': 'TLT', 'n': 21, 'trend': 250}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'GLD', 'IEF', 'TLT', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 30, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
