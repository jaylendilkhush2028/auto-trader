"""Backlog idea #431879 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix371180_supertrend; ix376474_ibs_reversion; ix372878_correlation_regime; ix371240_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431879
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix371180_supertrend; ix376474_ibs_reversion; ix372878_correlation_regime; ix371240_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SSO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "TLT", "GLD"]
    trade_symbols = ["TQQQ", "SSO", "XLK", "TLT", "GLD"]
    params = {'parts': [{'family': 'supertrend', 'symbols': ['TQQQ'], 'params': {'n': 8}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SSO'], 'params': {'entry': 0.18, 'exit': 0.35, 'max_hold': 10, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 504, 'q': 0.896, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'GLD', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'GLD', 'n': 4, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
