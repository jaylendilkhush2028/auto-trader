"""Backlog idea #354119 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp20_tug_of_war_regime_238481; sp13_ibs_reversion_154269.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 354119
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp20_tug_of_war_regime_238481; sp13_ibs_reversion_154269."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "TLT", "TQQQ"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['SPY', 'XLK', 'TLT', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'mode': 'smi', 'ma': 100, 'thr': 0.005, 'trend': 200, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
