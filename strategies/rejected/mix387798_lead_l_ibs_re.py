"""Backlog idea #387798 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_hyg_20_upro_shy; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 387798
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_hyg_20_upro_shy; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "UPRO", "SHY", "TQQQ"]
    trade_symbols = ["UPRO", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
