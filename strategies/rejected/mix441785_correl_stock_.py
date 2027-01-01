"""Backlog idea #441785 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix372867_correlation_regime; ix373018_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 441785
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix372867_correlation_regime; ix373018_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "TLT", "QQQ", "DIA", "TQQQ"]
    trade_symbols = ["UPRO", "TLT", "QQQ", "DIA", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 126, 'q': 0.8, 'trend': 320, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'DIA', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 10, 'trend': 128}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
