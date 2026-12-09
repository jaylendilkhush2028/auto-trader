"""Backlog idea #80120 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix43774_lead_lag; sp2_stock_bond_corr_regime_34172.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80120
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix43774_lead_lag; sp2_stock_bond_corr_regime_34172."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "XLK", "TLT", "QQQ"]
    trade_symbols = ["TQQQ", "SHY", "XLK", "TLT", "QQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'QQQ', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 10, 'trend': 188}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
