"""Backlog idea #30083 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_xrt_20_sso_ief; sp1_ibs_reversion_19416.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30083
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_xrt_20_sso_ief; sp1_ibs_reversion_19416."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "SSO", "IEF", "XLK"]
    trade_symbols = ["SSO", "IEF", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XRT', 'SSO', 'IEF'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.99, 'max_hold': 4, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
