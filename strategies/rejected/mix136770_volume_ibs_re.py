"""Backlog idea #136770 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp6_volume_reversal_69306; sp7_ibs_reversion_70544.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 136770
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp6_volume_reversal_69306; sp7_ibs_reversion_70544."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "QLD"]
    trade_symbols = ["TQQQ", "QLD"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['QQQ', 'TQQQ'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'k': 1, 'vol_n': 100, 'hi': 1.5, 'lo': 0.7, 'move': 0.005, 'mode': 'filter', 'hold': 2, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.18, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
