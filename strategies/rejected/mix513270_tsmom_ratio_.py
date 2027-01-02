"""Backlog idea #513270 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_tsmom_tqqq_189_0_m; g_ratio_xhb_spy_200_sso_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513270
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_tsmom_tqqq_189_0_m; g_ratio_xhb_spy_200_sso_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XHB", "SPY", "SSO", "SHY"]
    trade_symbols = ["TQQQ", "SSO", "SHY"]
    params = {'parts': [{'family': 'tsmom', 'symbols': ['TQQQ'], 'params': {'n': 189, 'skip': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': True}
    overlays = []
