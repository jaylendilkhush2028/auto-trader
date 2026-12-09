"""Backlog idea #45795 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22820; sp2_stock_bond_corr_regime_32589; sp1_ibs_reversion_20684.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45795
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22820; sp2_stock_bond_corr_regime_32589; sp1_ibs_reversion_20684."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "GLD", "TQQQ", "SPY", "SSO", "QLD", "UPRO"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "TLT", "UPRO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'GLD', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 132, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 5, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
