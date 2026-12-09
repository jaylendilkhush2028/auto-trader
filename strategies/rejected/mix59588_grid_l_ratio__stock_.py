"""Backlog idea #59588 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto53430_grid_ladder; sp1_ratio_regime_22623; sp2_stock_bond_corr_regime_33221.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59588
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto53430_grid_ladder; sp1_ratio_regime_22623; sp2_stock_bond_corr_regime_33221."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLI", "XLU", "QQQ", "TLT", "IWM", "XLK"]
    trade_symbols = ["TQQQ", "TLT", "XLK"]
    params = {'parts': [{'family': 'grid_ladder', 'symbols': ['TQQQ'], 'params': {'n': 14, 'levels': 6, 'step': 0.032}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'IWM', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 150}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
