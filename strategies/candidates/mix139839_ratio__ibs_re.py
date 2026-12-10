"""Backlog idea #139839 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp7_ratio_regime_71353; sp7_ibs_reversion_71091.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 139839
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp7_ratio_regime_71353; sp7_ibs_reversion_71091."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "TLT", "XLK"]
    trade_symbols = ["QQQ", "TLT", "XLK"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.792, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
