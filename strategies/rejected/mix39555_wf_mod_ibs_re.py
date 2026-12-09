"""Backlog idea #39555 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_wf_model_25281; sp1_ibs_reversion_18653.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39555
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_wf_model_25281; sp1_ibs_reversion_18653."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "QLD"]
    trade_symbols = ["SMH", "QLD"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lasso', 'train': 500, 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
