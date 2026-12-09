"""Backlog idea #38776 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_wf_model_26159; sp1_hmm_regime_25615.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38776
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_wf_model_26159; sp1_hmm_regime_25615."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD"]
    trade_symbols = ["QLD"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['QLD'], 'params': {'model': 'lasso', 'min_train': 750, 'refit': 158}, 'overlays': [], 'trade_symbols': None}, {'family': 'hmm_regime', 'symbols': ['QLD'], 'params': {'thr': 0.25}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
