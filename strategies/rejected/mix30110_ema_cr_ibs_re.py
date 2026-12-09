"""Backlog idea #30110 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: pa_ema_cross_qqq_50_200; sp1_ibs_reversion_21379.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30110
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: pa_ema_cross_qqq_50_200; sp1_ibs_reversion_21379."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "QLD"]
    trade_symbols = ["QQQ", "QLD"]
    params = {'parts': [{'family': 'ema_cross', 'symbols': ['QQQ'], 'params': {'fast': 50, 'slow': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
