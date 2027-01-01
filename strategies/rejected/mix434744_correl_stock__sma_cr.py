"""Backlog idea #434744 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix376539_correlation_regime; sp23_stock_bond_corr_regime_431837; g_cross_tqqq_100_200.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434744
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix376539_correlation_regime; sp23_stock_bond_corr_regime_431837; g_cross_tqqq_100_200."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD", "TLT", "QLD", "SMH", "IEF", "TQQQ"]
    trade_symbols = ["QLD", "TLT", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'GLD', 'TLT', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'TLT', 'n': 24, 'lookback': 504, 'q': 0.75, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH', 'IEF', 'TQQQ', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'IEF', 'n': 22, 'trend': 128}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'sma_cross', 'symbols': ['TQQQ'], 'params': {'fast': 100, 'slow': 200}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
