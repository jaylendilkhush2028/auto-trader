"""Backlog idea #29923 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto14339_vix_term_structure; g_ibs_qqq_0p1_0p7_5_0; evo9928_evo9753_g_lead_hyg_40_xlk_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29923
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto14339_vix_term_structure; g_ibs_qqq_0p1_0p7_5_0; evo9928_evo9753_g_lead_hyg_40_xlk_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["^VIX", "^VIX3M", "QQQ", "GLD", "HYG", "XLK", "SHY", "SPY"]
    trade_symbols = ["QQQ", "GLD", "XLK", "SHY"]
    params = {'parts': [{'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'QQQ', 'GLD'], 'params': {'n': 7, 'threshold': 1.0, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': True}
    overlays = []
