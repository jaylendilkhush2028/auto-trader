"""Backlog idea #438237 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix379977_ibs_reversion; ix379978_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438237
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix379977_ibs_reversion; ix379978_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "IEF", "TLT", "GLD"]
    trade_symbols = ["TQQQ", "QQQ", "IEF", "TLT", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.09, 'exit': 0.56, 'max_hold': 12, 'trend': 0}, 'overlays': ['scale_out', 'time_exit'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'GLD', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 200}, 'overlays': ['market_trend'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
