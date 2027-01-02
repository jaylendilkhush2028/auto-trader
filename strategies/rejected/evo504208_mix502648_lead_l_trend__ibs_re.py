"""Backlog idea #504208 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lead_hyg_20_qld_shy; sp24_trend_and_vol_494500; auto490096_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 504208
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lead_hyg_20_qld_shy; sp24_trend_and_vol_494500; auto490096_ibs_reversion | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QLD", "SHY", "SPY", "XLK", "GLD", "QQQ", "TQQQ"]
    trade_symbols = ["QLD", "SHY", "SPY", "XLK", "GLD", "QQQ", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 18, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['market_trend']
