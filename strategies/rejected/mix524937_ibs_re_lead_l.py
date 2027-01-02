"""Backlog idea #524937 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp25_ibs_reversion_513198; g_lead_hyg_20_upro_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 524937
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp25_ibs_reversion_513198; g_lead_hyg_20_upro_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "UPRO", "IEF"]
    trade_symbols = ["TQQQ", "UPRO", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.4, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': ['breakeven'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
