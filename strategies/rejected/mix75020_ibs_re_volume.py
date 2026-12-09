"""Backlog idea #75020 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp4_ibs_reversion_43557; sp6_volume_reversal_69434.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 75020
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp4_ibs_reversion_43557; sp6_volume_reversal_69434."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "XLK", "SHY"]
    trade_symbols = ["TQQQ", "XLK", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 30, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'XLK', 'SHY'], 'params': {'gauge': 'QQQ', 'risk_on': 'XLK', 'risk_off': 'SHY', 'k': 5, 'vol_n': 20, 'hi': 1.2, 'lo': 0.9, 'move': 0.0, 'mode': 'filter', 'hold': 2, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': False}
    overlays = []
