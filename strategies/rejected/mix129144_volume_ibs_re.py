"""Backlog idea #129144 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp6_volume_reversal_68985; sp1_ibs_reversion_19404.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 129144
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp6_volume_reversal_68985; sp1_ibs_reversion_19404."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ"]
    trade_symbols = ["SMH", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['IWM', 'SMH', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'k': 3, 'vol_n': 50, 'hi': 1.2, 'lo': 0.9, 'move': 0.005, 'mode': 'filter', 'hold': 1, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
