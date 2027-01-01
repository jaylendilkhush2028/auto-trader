"""Backlog idea #431760 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix374736_ibs_reversion; ix378197_trend_and_vol; g_lead_lqd_63_sso_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431760
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix374736_ibs_reversion; ix378197_trend_and_vol; g_lead_lqd_63_sso_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "XLK", "GLD", "LQD", "SSO", "SHY"]
    trade_symbols = ["TQQQ", "SPY", "XLK", "GLD", "SSO", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.294, 'exit': 0.4, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 32, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 605}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'SSO', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': True}
    overlays = []
