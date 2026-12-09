"""Backlog idea #76266 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22463; sp1_ibs_reversion_19624; sp2_stock_bond_corr_regime_33029.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76266
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22463; sp1_ibs_reversion_19624; sp2_stock_bond_corr_regime_33029."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "TLT", "SHY", "TQQQ", "QQQ", "QLD", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 5, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF', 'TQQQ']}], 'risk_parity': False}
    overlays = []
