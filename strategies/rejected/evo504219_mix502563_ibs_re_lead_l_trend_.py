"""Backlog idea #504219 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix481785_ibs_reversion; g_lead_lqd_63_sso_shy; sp24_trend_and_vol_494477 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 504219
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix481785_ibs_reversion; g_lead_lqd_63_sso_shy; sp24_trend_and_vol_494477 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "SSO", "SHY", "SPY", "GLD"]
    trade_symbols = ["TQQQ", "SSO", "SHY", "SPY", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'SSO', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD'], 'params': {'on': 'SPY', 'trend': 300, 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 226}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
