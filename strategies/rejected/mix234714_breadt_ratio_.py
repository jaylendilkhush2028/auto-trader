"""Backlog idea #234714 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_bscaled_multi_200_upro_shy; g_ratio_xrt_xlp_50_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 234714
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_bscaled_multi_200_upro_shy; g_ratio_xrt_xlp_50_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "UPRO", "SHY", "XRT", "XLP", "SSO"]
    trade_symbols = ["UPRO", "SHY", "SSO", "IEF"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'UPRO', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'UPRO', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'SSO', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
