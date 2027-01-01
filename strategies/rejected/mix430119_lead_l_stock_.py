"""Backlog idea #430119 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_lead_lqd_63_tqqq_shy; ix374633_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430119
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_lead_lqd_63_tqqq_shy; ix374633_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "QQQ", "TLT", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "TLT", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'GLD'], 'params': {'eq': 'QQQ', 'bond': 'GLD', 'n': 6, 'trend': 150}, 'overlays': ['market_trend'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
