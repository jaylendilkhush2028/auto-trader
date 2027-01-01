"""Backlog idea #450628 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_sma_qld_200_w; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 450628
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_sma_qld_200_w; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "TQQQ"]
    trade_symbols = ["QLD", "TQQQ"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['QLD'], 'params': {'n': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
