"""Backlog idea #139745 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp4_ibs_reversion_43506; auto53602_lead_lag | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 139745
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp4_ibs_reversion_43506; auto53602_lead_lag | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "IEF", "SHY", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 5, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF', 'SHY', 'GLD'], 'params': {'leader': 'HYG', 'n': 14, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = ['market_trend']
