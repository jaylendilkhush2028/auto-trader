"""Backlog idea #325382 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_xhb_spy_200_tqqq_shy; sp16_lead_lag_189570; sp18_trend_and_vol_214340.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325382
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_xhb_spy_200_tqqq_shy; sp16_lead_lag_189570; sp18_trend_and_vol_214340."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "TQQQ", "SHY", "HYG", "XLK", "IEF", "DIA", "GLD", "UPRO"]
    trade_symbols = ["TQQQ", "SHY", "IEF", "SPY", "GLD", "UPRO"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'TQQQ', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'IEF', 'DIA', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'UPRO'], 'params': {'on': 'SPY', 'trend': 200, 'n': 64, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
