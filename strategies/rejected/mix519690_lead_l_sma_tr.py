"""Backlog idea #519690 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_lead_lqd_20_tqqq_shy; g_sma_tqqq_200_d.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519690
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_lead_lqd_20_tqqq_shy; g_sma_tqqq_200_d."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
