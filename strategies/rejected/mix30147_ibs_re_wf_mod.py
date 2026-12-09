"""Backlog idea #30147 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_20458; sp1_wf_model_25059.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30147
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_20458; sp1_wf_model_25059."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLU"]
    trade_symbols = ["TQQQ", "XLU"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.25, 'exit': 0.35, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['XLU'], 'params': {'model': 'ensemble', 'thr': 0.44, 'min_train': 1000}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
