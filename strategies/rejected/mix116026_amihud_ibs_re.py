"""Backlog idea #116026 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp6_amihud_regime_66768; sp1_ibs_reversion_18807.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 116026
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp6_amihud_regime_66768; sp1_ibs_reversion_18807."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SPY", "GLD", "TLT", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'GLD', 'TLT', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 5, 'lookback': 504, 'q': 0.8, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 3}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
