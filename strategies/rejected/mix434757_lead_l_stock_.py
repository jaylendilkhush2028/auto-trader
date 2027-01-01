"""Backlog idea #434757 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_hyg_20_tqqq_ief; sp23_stock_bond_corr_regime_431914.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434757
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_hyg_20_tqqq_ief; sp23_stock_bond_corr_regime_431914."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "TQQQ", "IEF", "XLK", "TLT", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "XLK", "TLT", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'IEF', 'n': 10, 'trend': 150}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
