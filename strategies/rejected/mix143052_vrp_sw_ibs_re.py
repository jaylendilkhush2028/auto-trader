"""Backlog idea #143052 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix86560_vrp_switch; auto57261_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 143052
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix86560_vrp_switch; auto57261_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["^VIX", "SPY", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'vrp_switch', 'symbols': ['^VIX', 'SPY', 'TQQQ', 'SHY'], 'params': {'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'n': 12}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.188, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
