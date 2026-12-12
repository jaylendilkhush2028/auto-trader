"""Backlog idea #325442 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_lead_xlu_63_sso_ief; sp18_trend_and_vol_214280.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325442
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_lead_xlu_63_sso_ief; sp18_trend_and_vol_214280."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLU", "SSO", "IEF", "SPY", "QQQ", "GLD"]
    trade_symbols = ["SSO", "IEF", "SPY", "QQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'SSO', 'IEF'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 150, 'n': 32, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
