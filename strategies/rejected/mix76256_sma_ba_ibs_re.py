"""Backlog idea #76256 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_band_tqqq_200_0p05; sp1_ibs_reversion_20237.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76256
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_band_tqqq_200_0p05; sp1_ibs_reversion_20237."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ"]
    trade_symbols = ["TQQQ"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.05}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
