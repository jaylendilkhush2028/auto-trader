"""Backlog idea #53286 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_33477; sp1_ibs_reversion_19886.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53286
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_33477; sp1_ibs_reversion_19886."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 8, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.3, 'exit': 0.64, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
