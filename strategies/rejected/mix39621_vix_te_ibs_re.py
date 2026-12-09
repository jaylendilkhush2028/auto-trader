"""Backlog idea #39621 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto14068_vix_term_structure; ix31509_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39621
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto14068_vix_term_structure; ix31509_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["^VIX", "^VIX3M", "TQQQ", "GLD", "XLK"]
    trade_symbols = ["TQQQ", "GLD", "XLK"]
    params = {'parts': [{'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'TQQQ', 'GLD'], 'params': {'n': 3, 'threshold': 0.99, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'exit': 0.96}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
