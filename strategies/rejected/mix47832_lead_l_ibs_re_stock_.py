"""Backlog idea #47832 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_24419; sp1_ibs_reversion_18839; sp2_stock_bond_corr_regime_32766.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47832
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_24419; sp1_ibs_reversion_18839; sp2_stock_bond_corr_regime_32766."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "SMH", "SSO", "QQQ", "QLD", "TLT", "TQQQ"]
    trade_symbols = ["SMH", "IEF", "SSO", "QQQ", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'SMH'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SSO'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'TQQQ']}], 'risk_parity': True}
    overlays = []
