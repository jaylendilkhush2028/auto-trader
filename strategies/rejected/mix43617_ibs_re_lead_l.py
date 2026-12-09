"""Backlog idea #43617 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_19161; sp1_lead_lag_24170.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43617
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_19161; sp1_lead_lag_24170."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XHB", "XLK", "SHY", "UPRO", "GLD"]
    trade_symbols = ["SMH", "UPRO", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.36, 'exit': 0.7, 'max_hold': 2, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XHB', 'XLK', 'SHY', 'UPRO', 'GLD'], 'params': {'leader': 'XHB', 'n': 202, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': True}
    overlays = []
