"""Backlog idea #45712 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp3_seasonal_switch_42632; sp1_ibs_reversion_20332.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45712
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp3_seasonal_switch_42632; sp1_ibs_reversion_20332."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "SPY", "SHY", "QLD"]
    trade_symbols = ["QQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'seasonal_switch', 'symbols': ['QQQ', 'IEF', 'SPY', 'SHY'], 'params': {'risky': ['QQQ'], 'safe': ['IEF'], 'months': [10, 11, 12, 1, 2, 3, 4, 5, 6, 7]}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.188, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
