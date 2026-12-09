"""Backlog idea #87072 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp2_anchor_52w_38417; auto57393_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87072
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp2_anchor_52w_38417; auto57393_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ', 'GLD'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'window': 126, 'hist': 756, 'beta': 1.0, 'mode': 'level', 'freq': 'D', 'thr': 0.95}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.28, 'exit': 0.64, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
