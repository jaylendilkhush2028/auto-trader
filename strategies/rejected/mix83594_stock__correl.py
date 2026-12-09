"""Backlog idea #83594 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_33682; sp1_correlation_regime_28249.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83594
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp2_stock_bond_corr_regime_33682; sp1_correlation_regime_28249."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "XLK", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "IEF"]
    trade_symbols = ["QQQ", "TLT", "XLK", "TQQQ", "QLD", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 8, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 10, 'lookback': 504, 'q': 0.9, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
