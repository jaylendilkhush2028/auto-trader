"""Backlog idea #430013 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix373012_amihud_regime; ix371212_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430013
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix373012_amihud_regime; ix371212_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SPY", "GLD", "TLT", "QLD"]
    trade_symbols = ["SPY", "TLT", "QLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'GLD', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'SPY', 'risk_off': 'TLT', 'n': 5, 'lookback': 403, 'q': 0.8, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 4}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.3, 'exit': 0.42, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
