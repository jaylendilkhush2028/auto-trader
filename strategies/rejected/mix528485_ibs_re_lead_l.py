"""Backlog idea #528485 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp25_ibs_reversion_513131; g_lead_lqd_20_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 528485
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp25_ibs_reversion_513131; g_lead_lqd_20_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "LQD", "TQQQ", "IEF"]
    trade_symbols = ["QLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
