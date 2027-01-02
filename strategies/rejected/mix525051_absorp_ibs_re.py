"""Backlog idea #525051 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp25_absorption_regime_517340; sp25_ibs_reversion_513113.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 525051
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp25_absorption_regime_517340; sp25_ibs_reversion_513113."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "TQQQ", "XLP"]
    trade_symbols = ["TQQQ", "XLP"]
    params = {'parts': [{'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'TQQQ', 'XLP'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 252, 'top': 2, 'fast': 21, 'slow': 126, 'enter': 0.75, 'exit': -0.5, 'risk_on': 'TQQQ', 'risk_off': 'XLP', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'XLP']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.64, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
