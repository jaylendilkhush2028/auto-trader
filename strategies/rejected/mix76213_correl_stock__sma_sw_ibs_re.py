"""Backlog idea #76213 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_29244; sp2_stock_bond_corr_regime_33806; sp6_sma_switch_61523; sp1_ibs_reversion_18476.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76213
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_29244; sp2_stock_bond_corr_regime_33806; sp6_sma_switch_61523; sp1_ibs_reversion_18476."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "IEF", "TLT", "TQQQ", "QQQ", "SPY", "GLD"]
    trade_symbols = ["UPRO", "IEF", "XLK", "TLT", "TQQQ", "QQQ", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.9, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'GLD'], 'params': {'on': 'QQQ', 'n': 600, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
