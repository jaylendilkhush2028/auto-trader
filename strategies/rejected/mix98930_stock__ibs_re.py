"""Backlog idea #98930 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp8_stock_bond_corr_regime_89121; auto53521_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 98930
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp8_stock_bond_corr_regime_89121; auto53521_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "QLD", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'QLD', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 6, 'trend': 188}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
