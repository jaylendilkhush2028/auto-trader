"""Backlog idea #438247 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix379978_stock_bond_corr_regime; g_sma_tqqq_150_d.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438247
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix379978_stock_bond_corr_regime; g_sma_tqqq_150_d."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "TLT", "GLD", "TQQQ"]
    trade_symbols = ["QQQ", "IEF", "TLT", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'GLD', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 200}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
