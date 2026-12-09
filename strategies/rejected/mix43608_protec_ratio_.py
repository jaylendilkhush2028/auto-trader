"""Backlog idea #43608 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp3_protective_aa_41914; sp1_ratio_regime_23091.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43608
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp3_protective_aa_41914; sp1_ratio_regime_23091."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "IEF", "GLD", "XLI", "XLU", "TLT", "SHY", "QLD"]
    trade_symbols = ["SPY", "QQQ", "IWM", "IEF", "GLD", "QLD", "SHY"]
    params = {'parts': [{'family': 'protective_aa', 'symbols': ['SPY', 'QQQ', 'IWM', 'IEF', 'GLD'], 'params': {'risky': ['SPY', 'QQQ', 'IWM'], 'safe': ['GLD'], 'top_k': 2, 'protection': 1, 'n': 158}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'SHY', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 52, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
