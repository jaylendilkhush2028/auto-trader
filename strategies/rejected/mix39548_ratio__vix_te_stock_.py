"""Backlog idea #39548 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ratio_regime_22437; g_vixts_tqqq_gld_3_1p0; sp2_stock_bond_corr_regime_32928.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39548
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ratio_regime_22437; g_vixts_tqqq_gld_3_1p0; sp2_stock_bond_corr_regime_32928."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "TLT", "QLD", "^VIX", "^VIX3M", "TQQQ", "GLD", "XLK", "SPY", "SHY"]
    trade_symbols = ["QLD", "TLT", "TQQQ", "GLD", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'TQQQ', 'GLD'], 'params': {'n': 3, 'threshold': 1.0, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'QLD', 'SHY'], 'params': {'eq': 'QLD', 'bond': 'SHY', 'n': 6, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
