"""Backlog idea #76314 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: auto57793_amihud_regime; sp1_ibs_reversion_19254.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76314
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: auto57793_amihud_regime; sp1_ibs_reversion_19254."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "UPRO", "TQQQ"]
    trade_symbols = ["UPRO", "TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['DIA', 'UPRO'], 'params': {'gauge': 'DIA', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 21, 'lookback': 756, 'q': 0.9, 'mode': 'rebound', 'trend': 50, 'freq': 'W', 'fast': 10}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.3, 'exit': 0.4, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
