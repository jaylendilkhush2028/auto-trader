"""Backlog idea #55367 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_23359; sp5_stock_bond_corr_regime_49828.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55367
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_23359; sp5_stock_bond_corr_regime_49828."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "UPRO", "XLK", "TLT", "XLY", "TQQQ"]
    trade_symbols = ["UPRO", "IEF", "XLK", "TLT", "XLY", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'UPRO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'XLY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 160}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
