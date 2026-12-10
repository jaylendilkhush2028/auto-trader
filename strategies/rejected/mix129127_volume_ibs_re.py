"""Backlog idea #129127 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp6_volume_reversal_69247; auto53521_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 129127
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp6_volume_reversal_69247; auto53521_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['IWM', 'TQQQ', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'k': 2, 'vol_n': 50, 'hi': 2.0, 'lo': 1.0, 'move': 0.005, 'mode': 'filter', 'hold': 3, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
