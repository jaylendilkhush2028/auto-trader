"""Backlog idea #38775 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_correlation_regime_28626; sp2_stock_bond_corr_regime_32764; g_ratio_iwm_spy_200_qqq_gld.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38775
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_correlation_regime_28626; sp2_stock_bond_corr_regime_32764; g_ratio_iwm_spy_200_qqq_gld."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD", "QQQ", "TLT", "IWM", "SPY"]
    trade_symbols = ["TQQQ", "GLD", "QQQ", "TLT", "XLK"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 30, 'lookback': 126, 'q': 0.7, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 100}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 200, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
