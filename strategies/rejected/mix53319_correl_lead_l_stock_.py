"""Backlog idea #53319 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp2_correlation_regime_34754; sp1_lead_lag_23599; sp2_stock_bond_corr_regime_33655.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53319
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp2_correlation_regime_34754; sp1_lead_lag_23599; sp2_stock_bond_corr_regime_33655."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "SMH", "HYG", "TLT", "QLD", "QQQ"]
    trade_symbols = ["SMH", "IEF", "QLD", "XLK", "TLT", "QQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'QLD'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'QQQ', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 5, 'trend': 200}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT', 'QQQ']}], 'risk_parity': False}
    overlays = []
