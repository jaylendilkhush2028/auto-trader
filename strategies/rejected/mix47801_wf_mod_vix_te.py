"""Backlog idea #47801 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_wf_model_27501; g_vixts_qld_gld_3_1p0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47801
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_wf_model_27501; g_vixts_qld_gld_3_1p0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "^VIX", "^VIX3M", "QLD", "GLD"]
    trade_symbols = ["SMH", "QLD", "GLD"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lasso', 'thr': 0.44, 'train': 700}, 'overlays': [], 'trade_symbols': None}, {'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'QLD', 'GLD'], 'params': {'n': 3, 'threshold': 1.0, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
