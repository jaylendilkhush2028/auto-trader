"""Backlog idea #30086 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20580; sp1_wf_model_25071; evo9900_evo9757_g_lead_hyg_40_qqq_tlt.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30086
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20580; sp1_wf_model_25071; evo9900_evo9757_g_lead_hyg_40_qqq_tlt."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UPRO", "SPY", "HYG", "QQQ", "TLT"]
    trade_symbols = ["UPRO", "SPY", "QQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['SPY'], 'params': {'model': 'lda', 'thr': 0.44, 'train': 1500}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
