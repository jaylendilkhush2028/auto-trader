"""Backlog idea #186335 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp9_amihud_regime_105557; sp1_ibs_reversion_18936.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 186335
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp9_amihud_regime_105557; sp1_ibs_reversion_18936."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "SHY", "TQQQ"]
    trade_symbols = ["SMH", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 8}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
