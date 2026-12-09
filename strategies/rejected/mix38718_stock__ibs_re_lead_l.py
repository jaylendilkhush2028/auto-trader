"""Backlog idea #38718 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32737; sp1_ibs_reversion_20116; sp1_lead_lag_22583.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38718
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_32737; sp1_ibs_reversion_20116; sp1_lead_lag_22583."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "TQQQ", "HYG", "QQQ", "IEF", "GLD"]
    trade_symbols = ["TQQQ", "TLT", "XLK", "QQQ", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 160}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.18, 'exit': 0.7, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 180, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
