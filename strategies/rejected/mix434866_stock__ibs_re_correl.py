"""Backlog idea #434866 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431781; ix378212_ibs_reversion; ix376475_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434866
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp23_stock_bond_corr_regime_431781; ix378212_ibs_reversion; ix376475_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "TQQQ", "SPY", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD"]
    trade_symbols = ["QQQ", "IEF", "TQQQ", "QLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'TQQQ', 'SPY', 'IEF'], 'params': {'eq': 'TQQQ', 'bond': 'IEF', 'n': 9, 'trend': 300}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['QQQ', 'IEF', 'TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 12, 'lookback': 315, 'q': 0.875, 'trend': 200, 'freq': 'W'}, 'overlays': ['breakeven'], 'trade_symbols': ['QLD']}], 'risk_parity': True}
    overlays = []
