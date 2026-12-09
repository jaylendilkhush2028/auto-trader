"""Backlog idea #39536 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_22645; sp1_ibs_reversion_21206.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39536
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_22645; sp1_ibs_reversion_21206."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EEM", "QQQ", "SHY", "TLT", "GLD", "SPY", "DIA", "QLD", "TQQQ"]
    trade_symbols = ["QLD", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['EEM', 'QQQ', 'SHY', 'TLT', 'GLD', 'SPY', 'DIA', 'QLD'], 'params': {'leader': 'EEM', 'n': 126, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.225, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
