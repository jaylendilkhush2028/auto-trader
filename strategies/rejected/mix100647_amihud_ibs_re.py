"""Backlog idea #100647 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp6_amihud_regime_68337; sp1_ibs_reversion_18807.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100647
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp6_amihud_regime_68337; sp1_ibs_reversion_18807."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "DIA"]
    trade_symbols = ["TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'TQQQ', 'DIA'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 504, 'q': 0.9, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
