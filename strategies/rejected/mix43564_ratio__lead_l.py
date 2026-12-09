"""Backlog idea #43564 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ratio_regime_23032; sp1_lead_lag_23795.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43564
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ratio_regime_23032; sp1_lead_lag_23795."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "QLD", "HYG", "SHY", "TLT"]
    trade_symbols = ["QLD", "IEF", "QQQ", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 120, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'IEF', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
