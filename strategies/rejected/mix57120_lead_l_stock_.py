"""Backlog idea #57120 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_23614; sp2_stock_bond_corr_regime_33749.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57120
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_23614; sp2_stock_bond_corr_regime_33749."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "QLD", "QQQ", "TLT", "TQQQ"]
    trade_symbols = ["QLD", "IEF", "QQQ", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 150}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
