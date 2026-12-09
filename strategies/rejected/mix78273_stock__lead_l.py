"""Backlog idea #78273 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix77776_stock_bond_corr_regime; sp1_lead_lag_24277.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78273
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix77776_stock_bond_corr_regime; sp1_lead_lag_24277."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "TLT", "TQQQ", "HYG", "XLK"]
    trade_symbols = ["QQQ", "IEF", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
