"""Backlog idea #234665 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_lead_hyg_20_upro_ief; g_ratio_xhb_spy_50_sso_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234665
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_lead_hyg_20_upro_ief; g_ratio_xhb_spy_50_sso_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "UPRO", "IEF", "XHB", "SPY", "SSO", "SHY"]
    trade_symbols = ["UPRO", "IEF", "SSO", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': True}
    overlays = []
