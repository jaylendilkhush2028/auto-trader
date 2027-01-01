"""Backlog idea #436421 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431734; ix378190_ibs_reversion; ix374665_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436421
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431734; ix378190_ibs_reversion; ix374665_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "QLD", "SPY", "TQQQ", "SMH", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "TLT"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TQQQ', 'SMH', 'GLD'], 'params': {'eq': 'TQQQ', 'bond': 'GLD', 'n': 6, 'trend': 300}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD', 'TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 3, 'trend': 0}, 'overlays': ['atr_filter'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'IEF', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 10, 'lookback': 403, 'q': 0.85, 'trend': 100, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
