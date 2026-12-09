"""Backlog idea #38786 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_32649; g_lead_lqd_126_qqq_shy; c5_vrp_switch_qqq_ief_qqq_ief; sp1_ibs_reversion_19327.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38786
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp2_stock_bond_corr_regime_32649; g_lead_lqd_126_qqq_shy; c5_vrp_switch_qqq_ief_qqq_ief; sp1_ibs_reversion_19327."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "XLY", "QQQ", "LQD", "SHY", "^VIX", "SPY", "IEF", "TQQQ"]
    trade_symbols = ["XLK", "TLT", "XLY", "QQQ", "SHY", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'XLY', 'QQQ'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 4, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'vrp_switch', 'symbols': ['^VIX', 'SPY', 'QQQ', 'IEF'], 'params': {'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
