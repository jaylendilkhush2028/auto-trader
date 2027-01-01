"""Backlog idea #438254 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_tsmom_tqqq_126_0_m; sp23_stock_bond_corr_regime_431943.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438254
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_tsmom_tqqq_126_0_m; sp23_stock_bond_corr_regime_431943."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "TLT", "IEF"]
    trade_symbols = ["TQQQ", "XLK", "TLT", "IEF"]
    params = {'parts': [{'family': 'tsmom', 'symbols': ['TQQQ'], 'params': {'n': 126, 'skip': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 6, 'trend': 225}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
