"""Backlog idea #513127 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_lead_lqd_20_sso_ief; g_ratio_xrt_xlp_50_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513127
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_lead_lqd_20_sso_ief; g_ratio_xrt_xlp_50_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "SSO", "IEF", "XRT", "XLP", "TQQQ"]
    trade_symbols = ["SSO", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'SSO', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
