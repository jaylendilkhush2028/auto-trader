"""Backlog idea #39580 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_19443; sp1_lead_lag_22288; sp2_stock_bond_corr_regime_32950.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39580
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_19443; sp1_lead_lag_22288; sp2_stock_bond_corr_regime_32950."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UPRO", "HYG", "XLK", "IEF", "SPY", "SHY", "TLT", "QQQ", "GLD"]
    trade_symbols = ["UPRO", "XLK", "TLT", "QQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 40, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'SHY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'GLD'], 'params': {'eq': 'QQQ', 'bond': 'GLD', 'n': 12}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
