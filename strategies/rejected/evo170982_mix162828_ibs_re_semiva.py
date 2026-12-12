"""Backlog idea #170982 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto57390_ibs_reversion; sp7_semivariance_regime_74790 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 170982
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto57390_ibs_reversion; sp7_semivariance_regime_74790 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1, 'exit': 0.99, 'max_hold': 7, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['IWM', 'TQQQ', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 21, 'lookback': 756, 'q': 0.6, 'mode': 'switch', 'target': 0.2, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = ['market_trend']
