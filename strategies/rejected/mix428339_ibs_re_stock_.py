"""Backlog idea #428339 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp16_ibs_reversion_187850; ix369377_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428339
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp16_ibs_reversion_187850; ix369377_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "TLT", "IEF", "SMH"]
    trade_symbols = ["TQQQ", "XLK", "TLT", "IEF", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'SMH', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 6, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
