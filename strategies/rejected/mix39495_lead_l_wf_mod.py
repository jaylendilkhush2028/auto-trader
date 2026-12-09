"""Backlog idea #39495 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: c5_ov_kelly_g_lead_hyg_40_qqq_ief; sp1_wf_model_26051.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39495
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: c5_ov_kelly_g_lead_hyg_40_qqq_ief; sp1_wf_model_26051."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SMH"]
    trade_symbols = ["QQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'ensemble', 'refit': 378, 'thr': 0.385}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
