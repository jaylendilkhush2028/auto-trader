"""Backlog idea #434868 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix373004_correlation_regime; sp23_stock_bond_corr_regime_431943.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434868
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix373004_correlation_regime; sp23_stock_bond_corr_regime_431943."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "IEF", "TQQQ"]
    trade_symbols = ["XLK", "TLT", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'cash', 'n': 10, 'lookback': 756, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 6, 'trend': 225}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
