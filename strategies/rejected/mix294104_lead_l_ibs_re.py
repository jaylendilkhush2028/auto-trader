"""Backlog idea #294104 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp16_lead_lag_189485; sp13_ibs_reversion_154269.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 294104
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp16_lead_lag_189485; sp13_ibs_reversion_154269."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SHY", "QQQ", "QLD", "TLT", "TQQQ"]
    trade_symbols = ["QLD", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ', 'QLD', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
