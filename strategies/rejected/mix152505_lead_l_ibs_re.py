"""Backlog idea #152505 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_22999; sp1_ibs_reversion_20639.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152505
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_22999; sp1_ibs_reversion_20639."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "SHY", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
