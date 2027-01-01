"""Backlog idea #436342 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp23_correlation_regime_432037; sp10_ibs_reversion_115959; sp23_stock_bond_corr_regime_431788 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436342
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp23_correlation_regime_432037; sp10_ibs_reversion_115959; sp23_stock_bond_corr_regime_431788 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "IEF", "SPY", "SMH", "SHY", "TQQQ", "QQQ", "TLT", "QLD"]
    trade_symbols = ["SMH", "SHY", "TQQQ", "QQQ", "TLT", "XLK", "IEF", "QLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'IEF', 'SPY', 'SMH', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 42, 'lookback': 126, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK', 'IEF', 'SMH', 'QLD', 'SPY'], 'params': {'eq': 'QLD', 'bond': 'IEF', 'n': 10, 'trend': 200}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'TLT', 'XLK', 'IEF', 'SMH', 'QLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
