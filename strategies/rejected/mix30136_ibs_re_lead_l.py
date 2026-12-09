"""Backlog idea #30136 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_19394; sp1_lead_lag_23678.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30136
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_19394; sp1_lead_lag_23678."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XHB", "SHY", "SMH", "GLD"]
    trade_symbols = ["XLK", "SMH", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.49, 'max_hold': 3, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XHB', 'XLK', 'SHY', 'SMH', 'GLD'], 'params': {'leader': 'XHB', 'n': 202, 'risk_on': ['SMH'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
