"""Backlog idea #431841 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix371203_lead_lag; ix374706_trend_and_vol.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431841
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix371203_lead_lag; ix374706_trend_and_vol."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "SPY", "XLK", "SMH", "GLD", "TQQQ"]
    trade_symbols = ["SMH", "TLT", "SPY", "XLK", "GLD", "QQQ", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'SPY', 'XLK', 'SMH'], 'params': {'leader': 'LQD', 'n': 64, 'risk_on': ['SMH'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'QQQ', 'SMH', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 125, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
