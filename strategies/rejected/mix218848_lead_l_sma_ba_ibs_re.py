"""Backlog idea #218848 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_shy; g_band_tqqq_200_0p05; sp1_ibs_reversion_18936.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 218848
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_shy; g_band_tqqq_200_0p05; sp1_ibs_reversion_18936."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
