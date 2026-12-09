"""Backlog idea #74966 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_20514; sp6_amihud_regime_66934.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74966
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_ibs_reversion_20514; sp6_amihud_regime_66934."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "SMH", "GLD", "SHY", "IEF", "TLT"]
    trade_symbols = ["TQQQ", "SMH", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.4, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'SHY', 'IEF', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'TLT', 'n': 42, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': True}
    overlays = []
