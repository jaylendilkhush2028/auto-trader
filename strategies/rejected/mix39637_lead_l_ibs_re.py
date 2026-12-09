"""Backlog idea #39637 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_21687; sp1_ibs_reversion_21284.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39637
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_21687; sp1_ibs_reversion_21284."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "SHY", "SSO", "UPRO", "TQQQ"]
    trade_symbols = ["UPRO", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SSO', 'UPRO'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.96}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
