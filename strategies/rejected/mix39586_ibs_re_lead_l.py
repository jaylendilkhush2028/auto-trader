"""Backlog idea #39586 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_20740; ix31576_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39586
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_20740; ix31576_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "HYG", "IEF", "GLD", "UPRO"]
    trade_symbols = ["XLK", "UPRO", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.225, 'exit': 0.7, 'max_hold': 20, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'GLD', 'UPRO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['breakeven', 'atr_filter'], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': False}
    overlays = []
