"""Backlog idea #438286 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_lead_lqd_20_tqqq_shy; sp23_seasonal_switch_432529.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438286
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_lead_lqd_20_tqqq_shy; sp23_seasonal_switch_432529."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "SMH", "TLT", "GLD", "IEF", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "SMH", "TLT", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'seasonal_switch', 'symbols': ['SMH', 'TLT', 'GLD', 'IEF', 'SPY'], 'params': {'risky': ['SMH'], 'safe': ['TLT'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT', 'GLD']}], 'risk_parity': True}
    overlays = []
