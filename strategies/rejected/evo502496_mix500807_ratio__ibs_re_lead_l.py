"""Backlog idea #502496 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xrt_xlp_50_sso_ief; ix481785_ibs_reversion; g_lead_lqd_20_qld_shy | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502496
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xrt_xlp_50_sso_ief; ix481785_ibs_reversion; g_lead_lqd_20_qld_shy | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "XLP", "SSO", "IEF", "TQQQ", "LQD", "QLD", "SHY", "SPY"]
    trade_symbols = ["SSO", "IEF", "TQQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'SSO', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = ['market_trend']
