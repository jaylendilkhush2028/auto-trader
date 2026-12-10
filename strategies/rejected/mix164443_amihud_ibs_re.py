"""Backlog idea #164443 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp6_amihud_regime_66942; sp7_ibs_reversion_70705.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 164443
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp6_amihud_regime_66942; sp7_ibs_reversion_70705."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 44, 'lookback': 252, 'q': 0.3, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
