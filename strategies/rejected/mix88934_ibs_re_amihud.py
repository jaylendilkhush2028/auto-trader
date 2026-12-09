"""Backlog idea #88934 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix50738_ibs_reversion; sp6_amihud_regime_66519.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 88934
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix50738_ibs_reversion; sp6_amihud_regime_66519."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "DIA", "QQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.84, 'max_hold': 9, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['DIA', 'QQQ', 'SHY', 'TQQQ'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 504, 'q': 0.99, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 2}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
