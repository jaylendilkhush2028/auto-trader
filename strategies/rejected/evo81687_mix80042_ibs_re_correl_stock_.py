"""Backlog idea #81687 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21379; sp2_correlation_regime_34690; sp2_stock_bond_corr_regime_33029 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81687
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21379; sp2_correlation_regime_34690; sp2_stock_bond_corr_regime_33029 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "TQQQ", "QQQ", "IEF", "SPY"]
    trade_symbols = ["QLD", "TQQQ", "SHY", "QQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 9, 'lookback': 189, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 5, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF', 'TQQQ']}], 'risk_parity': True}
    overlays = ['crash_vol']
