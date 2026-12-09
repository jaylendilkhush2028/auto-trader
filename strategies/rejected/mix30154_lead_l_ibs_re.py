"""Backlog idea #30154 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_21988; sp1_ibs_reversion_19615.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30154
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_21988; sp1_ibs_reversion_19615."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD", "QLD"]
    trade_symbols = ["QQQ", "GLD", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 3, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
