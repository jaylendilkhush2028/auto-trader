"""Backlog idea #436433 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix376423_correlation_regime; sp23_stock_bond_corr_regime_431943.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436433
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix376423_correlation_regime; sp23_stock_bond_corr_regime_431943."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "GLD", "IEF", "QLD", "TLT", "TQQQ"]
    trade_symbols = ["QLD", "IEF", "XLK", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'GLD', 'IEF', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 5, 'lookback': 252, 'q': 0.6, 'trend': 200, 'freq': 'W'}, 'overlays': ['scale_out', 'market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 6, 'trend': 225}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
