"""Backlog idea #30115 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lrs_spy_200_tqqq_tlt; sp1_ibs_reversion_20514; sp1_wf_model_25126.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30115
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lrs_spy_200_tqqq_tlt; sp1_ibs_reversion_20514; sp1_wf_model_25126."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "TLT", "SMH"]
    trade_symbols = ["TQQQ", "TLT", "SMH"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'TLT'], 'params': {'on': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.4, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lasso', 'min_train': 250, 'thr': 0.22}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
