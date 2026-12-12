"""Backlog idea #325428 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_20_qld_ief; sp18_trend_and_vol_214272.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325428
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_20_qld_ief; sp18_trend_and_vol_214272."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QLD", "IEF", "SPY", "XLK", "GLD", "XLY"]
    trade_symbols = ["QLD", "IEF", "SPY", "XLK", "GLD", "XLY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'XLY'], 'params': {'on': 'SPY', 'trend': 100, 'n': 20, 'risk_on': ['XLY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
