"""Backlog idea #47749 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_19141; sp1_lead_lag_23893.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47749
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_19141; sp1_lead_lag_23893."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "HYG", "XLK", "IEF", "SPY", "TQQQ"]
    trade_symbols = ["QLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
