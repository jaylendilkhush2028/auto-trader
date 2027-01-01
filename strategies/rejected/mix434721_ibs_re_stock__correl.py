"""Backlog idea #434721 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix376386_ibs_reversion; sp23_stock_bond_corr_regime_431805; ix376452_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434721
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix376386_ibs_reversion; sp23_stock_bond_corr_regime_431805; ix376452_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "TLT", "SPY", "SMH", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "IEF", "TQQQ", "SHY", "UPRO"]
    trade_symbols = ["QLD", "SMH", "TLT", "UPRO", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.225, 'exit': 0.35, 'max_hold': 4, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 5, 'trend': 140}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'IEF', 'SPY', 'TQQQ', 'SHY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 42, 'lookback': 76, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': True}
    overlays = []
