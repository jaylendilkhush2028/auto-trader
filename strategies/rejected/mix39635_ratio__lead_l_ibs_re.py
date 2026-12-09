"""Backlog idea #39635 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ratio_regime_21686; sp1_lead_lag_21780; sp1_ibs_reversion_20831.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39635
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ratio_regime_21686; sp1_lead_lag_21780; sp1_ibs_reversion_20831."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "SHY", "XLY", "QLD", "HYG", "XLK", "IEF", "SSO", "TQQQ"]
    trade_symbols = ["QLD", "SHY", "SSO", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'SHY', 'XLY', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'XLY', 'SSO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
