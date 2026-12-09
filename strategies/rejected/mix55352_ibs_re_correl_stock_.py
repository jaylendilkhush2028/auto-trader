"""Backlog idea #55352 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp4_ibs_reversion_43581; sp1_correlation_regime_29475; sp5_stock_bond_corr_regime_49752.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55352
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp4_ibs_reversion_43581; sp1_correlation_regime_29475; sp5_stock_bond_corr_regime_49752."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SHY", "QQQ", "TLT", "SPY"]
    trade_symbols = ["TQQQ", "QLD", "SHY", "QQQ", "TLT", "XLK"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.75, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK', 'TQQQ', 'SPY'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 5, 'trend': 188}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'XLK', 'TQQQ']}], 'risk_parity': True}
    overlays = []
