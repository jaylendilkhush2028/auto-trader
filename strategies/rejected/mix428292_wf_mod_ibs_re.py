"""Backlog idea #428292 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix369317_wf_model; ix367647_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428292
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix369317_wf_model; ix367647_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK"]
    trade_symbols = ["XLK"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['XLK'], 'params': {'model': 'lda', 'thr': 0.44, 'refit': 94, 'min_train': 400}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.225, 'exit': 0.448, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
