"""Backlog idea #430130 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_ratio_xrt_xlp_50_sso_ief; ix372976_oil_shock_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430130
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_ratio_xrt_xlp_50_sso_ief; ix372976_oil_shock_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "XLP", "SSO", "IEF", "USO", "QLD", "XLU"]
    trade_symbols = ["SSO", "IEF", "QLD", "XLU"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'SSO', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'oil_shock_regime', 'symbols': ['USO', 'QLD', 'XLU'], 'params': {'oil': 'USO', 'risk_on': 'QLD', 'risk_off': 'XLU', 'n': 5, 'skip': 0, 'signal': 'pct', 'thr': 0.2, 'lookback': 403, 'scale': False, 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLU']}], 'risk_parity': True}
    overlays = []
