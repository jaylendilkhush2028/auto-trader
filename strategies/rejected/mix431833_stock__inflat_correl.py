"""Backlog idea #431833 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix372906_stock_bond_corr_regime; ix374763_inflation_surge_regime; ix376404_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431833
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix372906_stock_bond_corr_regime; ix374763_inflation_surge_regime; ix376404_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "GLD", "TIP", "IEF", "DBC", "QLD", "SHY", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["XLK", "TLT", "GLD", "QLD", "SHY", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'GLD'], 'params': {'eq': 'XLK', 'bond': 'GLD', 'n': 6, 'trend': 225}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'DBC', 'QLD', 'SHY'], 'params': {'gauge': 'both', 'growth': 'QLD', 'hedge': 'SHY', 'n': 42, 'signal': 'ret', 'thr': 0.006, 'lookback': 252, 'trend': 200, 'freq': 'W'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 21, 'lookback': 151, 'q': 0.75, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
