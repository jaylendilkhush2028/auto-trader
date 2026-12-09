"""Backlog idea #53321 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_34102; sp1_lead_lag_22391; sp1_ibs_reversion_20879.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53321
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp2_stock_bond_corr_regime_34102; sp1_lead_lag_22391; sp1_ibs_reversion_20879."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "HYG", "QQQ", "IEF", "SSO", "QLD"]
    trade_symbols = ["XLK", "TLT", "SSO", "IEF", "QLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 128}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'SSO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
