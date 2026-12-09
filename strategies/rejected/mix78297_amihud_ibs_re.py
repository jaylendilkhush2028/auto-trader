"""Backlog idea #78297 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp6_amihud_regime_67633; sp1_ibs_reversion_19785.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78297
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp6_amihud_regime_67633; sp1_ibs_reversion_19785."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "UPRO", "SHY", "QLD"]
    trade_symbols = ["UPRO", "SHY", "QLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'UPRO', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
