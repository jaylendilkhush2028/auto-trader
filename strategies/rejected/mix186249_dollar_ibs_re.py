"""Backlog idea #186249 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp14_dollar_cycle_regime_169344; sp1_ibs_reversion_19404.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 186249
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp14_dollar_cycle_regime_169344; sp1_ibs_reversion_19404."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UUP", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'TQQQ', 'GLD'], 'params': {'dollar': 'UUP', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 189, 'signal': 'pct', 'thr': 0.2, 'ma': 150, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
