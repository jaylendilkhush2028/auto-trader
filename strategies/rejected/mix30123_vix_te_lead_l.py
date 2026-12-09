"""Backlog idea #30123 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_vixts_upro_gld_1_0p9; sp1_lead_lag_22370.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30123
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_vixts_upro_gld_1_0p9; sp1_lead_lag_22370."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["^VIX", "^VIX3M", "UPRO", "GLD", "HYG", "QQQ", "IEF", "SSO"]
    trade_symbols = ["UPRO", "GLD", "SSO", "IEF"]
    params = {'parts': [{'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'UPRO', 'GLD'], 'params': {'n': 1, 'threshold': 0.9, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SSO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
