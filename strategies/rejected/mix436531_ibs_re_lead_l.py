"""Backlog idea #436531 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp10_ibs_reversion_115959; g_lead_xlu_63_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436531
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp10_ibs_reversion_115959; g_lead_xlu_63_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLU", "SSO", "IEF"]
    trade_symbols = ["TQQQ", "SSO", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XLU', 'SSO', 'IEF'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': True}
    overlays = []
