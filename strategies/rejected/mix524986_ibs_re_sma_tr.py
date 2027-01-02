"""Backlog idea #524986 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp25_ibs_reversion_513133; g_sma_tqqq_200_d.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 524986
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp25_ibs_reversion_513133; g_sma_tqqq_200_d."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UPRO", "TQQQ"]
    trade_symbols = ["UPRO", "TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.175, 'exit': 0.7, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
