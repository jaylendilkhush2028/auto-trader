"""Backlog idea #38799 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_xhb_20_tqqq_shy; sp1_ibs_reversion_18524.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38799
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_xhb_20_tqqq_shy; sp1_ibs_reversion_18524."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "TQQQ", "SHY", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XHB', 'TQQQ', 'SHY'], 'params': {'leader': 'XHB', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.113, 'exit': 0.49, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
