"""Backlog idea #530215 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp25_ibs_reversion_513113; sp25_ratio_regime_514480.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 530215
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp25_ibs_reversion_513113; sp25_ratio_regime_514480."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLI", "XLU", "XLK", "GLD", "SHY", "UPRO", "TLT"]
    trade_symbols = ["TQQQ", "UPRO", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.64, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'GLD', 'SHY', 'UPRO', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}], 'risk_parity': True}
    overlays = []
