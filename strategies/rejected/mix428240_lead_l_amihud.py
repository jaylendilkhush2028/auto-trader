"""Backlog idea #428240 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_63_sso_shy; ix369334_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428240
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_63_sso_shy; ix369334_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "SSO", "SHY", "DIA", "TQQQ", "IEF"]
    trade_symbols = ["SSO", "SHY", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'SSO', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'IEF', 'SSO'], 'params': {'gauge': 'DIA', 'risk_on': 'SSO', 'risk_off': 'IEF', 'n': 63, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
