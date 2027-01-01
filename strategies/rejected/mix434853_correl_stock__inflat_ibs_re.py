"""Backlog idea #434853 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp23_correlation_regime_432085; sp23_stock_bond_corr_regime_431811; ix374763_inflation_surge_regime; ix378212_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434853
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp23_correlation_regime_432085; sp23_stock_bond_corr_regime_431811; ix374763_inflation_surge_regime; ix378212_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "QQQ", "IEF", "TLT", "QLD", "TIP", "DBC", "SHY", "TQQQ"]
    trade_symbols = ["SPY", "QQQ", "IEF", "TLT", "QLD", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'cash', 'n': 12, 'lookback': 252, 'q': 0.875, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SPY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'TLT', 'n': 5, 'trend': 160}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'DBC', 'QLD', 'SHY'], 'params': {'gauge': 'both', 'growth': 'QLD', 'hedge': 'SHY', 'n': 42, 'signal': 'ret', 'thr': 0.006, 'lookback': 252, 'trend': 200, 'freq': 'W'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
