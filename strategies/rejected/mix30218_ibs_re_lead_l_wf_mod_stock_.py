"""Backlog idea #30218 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20153; sp1_lead_lag_24390; sp1_wf_model_24696; evo9467_evo9317_g_sbcorr_qqq_tlt_21_200.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30218
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20153; sp1_lead_lag_24390; sp1_wf_model_24696; evo9467_evo9317_g_sbcorr_qqq_tlt_21_200."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "LQD", "QQQ", "TLT", "GLD", "IEF"]
    trade_symbols = ["QLD", "QQQ", "IEF", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 158, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'wf_model', 'symbols': ['QLD'], 'params': {'model': 'elastic_net'}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 300}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
