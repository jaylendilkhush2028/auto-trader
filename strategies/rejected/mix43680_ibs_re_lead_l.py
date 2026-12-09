"""Backlog idea #43680 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_20386; sp1_lead_lag_23852.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43680
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_20386; sp1_lead_lag_23852."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XHB", "XLK", "SHY", "IEF"]
    trade_symbols = ["TQQQ", "XLK", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.99, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XHB', 'XLK', 'SHY', 'IEF'], 'params': {'leader': 'XHB', 'n': 202, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}], 'risk_parity': True}
    overlays = []
