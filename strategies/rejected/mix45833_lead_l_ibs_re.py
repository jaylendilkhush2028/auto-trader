"""Backlog idea #45833 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_24170; sp1_ibs_reversion_20155.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45833
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_24170; sp1_ibs_reversion_20155."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "XLK", "SHY", "UPRO", "GLD"]
    trade_symbols = ["UPRO", "GLD", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XHB', 'XLK', 'SHY', 'UPRO', 'GLD'], 'params': {'leader': 'XHB', 'n': 202, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.18, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
