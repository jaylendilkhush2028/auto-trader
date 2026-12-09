"""Backlog idea #59550 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_19886; sp4_lead_lag_43898.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59550
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_ibs_reversion_19886; sp4_lead_lag_43898."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "XLK", "SHY", "IEF", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.3, 'exit': 0.64, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'IEF', 'TQQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
