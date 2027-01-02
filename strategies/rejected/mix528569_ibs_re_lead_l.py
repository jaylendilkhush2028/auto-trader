"""Backlog idea #528569 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp25_ibs_reversion_513616; g_lead_lqd_63_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 528569
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp25_ibs_reversion_513616; g_lead_lqd_63_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "QLD", "IEF"]
    trade_symbols = ["TQQQ", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
