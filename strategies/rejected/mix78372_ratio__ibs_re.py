"""Backlog idea #78372 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix77765_ratio_regime; sp1_ibs_reversion_18807.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78372
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix77765_ratio_regime; sp1_ibs_reversion_18807."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "TLT", "SHY", "UPRO", "TQQQ"]
    trade_symbols = ["UPRO", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'SHY', 'UPRO'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 52, 'risk_on': ['UPRO'], 'risk_off': ['TLT']}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
