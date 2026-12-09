"""Backlog idea #38802 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21422; sp1_wf_model_27353; sp1_lead_lag_24344.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38802
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21422; sp1_wf_model_27353; sp1_lead_lag_24344."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "LQD", "SHY", "GLD"]
    trade_symbols = ["TQQQ", "XLK", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.49, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['XLK'], 'params': {'model': 'gbm', 'min_train': 1000, 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'GLD'], 'params': {'leader': 'LQD', 'n': 252, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}], 'risk_parity': True}
    overlays = []
