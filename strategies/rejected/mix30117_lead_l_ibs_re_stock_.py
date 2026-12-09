"""Backlog idea #30117 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22078; sp1_ibs_reversion_20351; evo9825_evo9503_evo9330_g_sbcorr_qqq_ief_21_100.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30117
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22078; sp1_ibs_reversion_20351; evo9825_evo9503_evo9330_g_sbcorr_qqq_ief_21_100."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "IEF", "TLT"]
    trade_symbols = ["QQQ", "TLT", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'IEF', 'TLT'], 'params': {'leader': 'LQD', 'n': 158, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.158, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF'], 'params': {'eq': 'QQQ', 'bond': 'IEF', 'n': 5, 'trend': 150}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
