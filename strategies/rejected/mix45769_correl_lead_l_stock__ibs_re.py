"""Backlog idea #45769 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix31644_correlation_regime; sp1_lead_lag_22184; sp2_stock_bond_corr_regime_32775; sp1_ibs_reversion_20064.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45769
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix31644_correlation_regime; sp1_lead_lag_22184; sp2_stock_bond_corr_regime_32775; sp1_ibs_reversion_20064."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "HYG", "QQQ", "SHY", "SMH", "GLD", "IEF", "TLT", "UPRO", "TQQQ"]
    trade_symbols = ["QLD", "SMH", "IEF", "XLK", "TLT", "UPRO", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 10, 'lookback': 756, 'q': 0.9375, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SMH', 'GLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'UPRO'], 'params': {'eq': 'UPRO', 'bond': 'TLT', 'n': 5, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.225, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
