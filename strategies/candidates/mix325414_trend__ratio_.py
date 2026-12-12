"""Backlog idea #325414 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214164; g_ratio_xhb_spy_50_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325414
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp18_trend_and_vol_214164; g_ratio_xhb_spy_50_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "SSO", "XHB", "TQQQ", "SHY"]
    trade_symbols = ["SPY", "QQQ", "GLD", "SSO", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'SSO'], 'params': {'on': 'SPY', 'trend': 70, 'n': 30, 'risk_on': ['SSO'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'TQQQ', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
