"""Backlog idea #45813 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp3_sma_switch_42359; sp2_stock_bond_corr_regime_32578; sp1_correlation_regime_29077.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45813
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp3_sma_switch_42359; sp2_stock_bond_corr_regime_32578; sp1_correlation_regime_29077."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SPY", "IEF", "XLK", "SHY", "TLT", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO"]
    trade_symbols = ["XLK", "SHY", "TLT", "SPY", "QLD", "UPRO", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'SPY', 'IEF', 'XLK', 'SHY'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 12, 'trend': 160}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 21, 'lookback': 504, 'q': 0.75, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
