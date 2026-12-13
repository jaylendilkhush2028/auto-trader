"""Backlog idea #345209 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp19_ibs_reversion_221085; g_tsmom_tqqq_126_0_m.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 345209
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp19_ibs_reversion_221085; g_tsmom_tqqq_126_0_m."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'tsmom', 'symbols': ['TQQQ'], 'params': {'n': 126, 'skip': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
