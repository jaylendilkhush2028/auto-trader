"""Backlog idea #43652 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_24315; sp3_trend_and_vol_41899; sp1_ibs_reversion_21151.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43652
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_24315; sp3_trend_and_vol_41899; sp1_ibs_reversion_21151."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "TQQQ", "XLK", "GLD", "SSO"]
    trade_symbols = ["TQQQ", "SHY", "SPY", "XLK", "GLD", "SSO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD'], 'long_n': 202}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['SSO'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
