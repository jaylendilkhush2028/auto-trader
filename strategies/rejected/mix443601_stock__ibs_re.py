"""Backlog idea #443601 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix379978_stock_bond_corr_regime; ix387101_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 443601
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix379978_stock_bond_corr_regime; ix387101_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "TLT", "GLD", "TQQQ"]
    trade_symbols = ["QQQ", "IEF", "TLT", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'GLD', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 200}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 10, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
